import os
import subprocess
import json
import requests
import time
import shutil

# --- CONFIGURATION ---
MODEL = "phi3:mini" # Updated from llama3.2:latest
THRESHOLD = 100.0
MAX_LOOPS = 5
SRC_DIR = "src"
MANUAL_DIR = "tests_manual"
GUIDED_DIR = "tests_ai_guided_phi"

os.makedirs(GUIDED_DIR, exist_ok=True)
best_cov_scores = {}
last_errors = {}

def run_coverage(test_paths):
    """Runs pytest-cov and returns the JSON report and raw output."""
    valid_paths = []
    for p in test_paths:
        if os.path.exists(p):
            # Check if it's a directory and has files, or if it's a single file
            if os.path.isdir(p):
                if os.listdir(p):
                    valid_paths.append(p)
            else:
                valid_paths.append(p)

    if not valid_paths:
        return None, "No valid test files or directories found."
    
    # Run pytest with JSON coverage report
    cmd = ["pytest", f"--cov={SRC_DIR}", "--cov-report=json"] + valid_paths
    env = os.environ.copy()
    env["PYTHONPATH"] = "."
    result = subprocess.run(cmd, env=env, capture_output=True, text=True)
    
    # Verify JSON was generated
    if not os.path.exists("coverage.json"): 
        return None, result.stderr + result.stdout
    
    with open("coverage.json") as f: 
        data = json.load(f)
    return data, result.stderr + result.stdout

def find_manual_test(src_filename):
    """Finds the corresponding manual baseline test."""
    base = src_filename.replace(".py", "")
    if not os.path.exists(MANUAL_DIR):
        return None
    for manual_file in os.listdir(MANUAL_DIR):
        if base in manual_file and manual_file.endswith(".py"):
            return os.path.join(MANUAL_DIR, manual_file)
    return None

def get_ai_feedback_test(filename, missing_lines, current_cov, last_error=""):
    with open(os.path.join(SRC_DIR, filename), "r") as f:
        source_code = f.read()

    # If the previous loop failed, we tell the AI exactly why
    error_feedback = ""
    if last_error:
        # Extract the last few lines of the error to avoid context window overflow
        short_error = "\n".join(last_error.splitlines()[-10:])
        error_feedback = f"\n[PREVIOUS ATTEMPT FAILED]:\n{short_error}\nFix this error in your new code!"

    with open(guided_test_path, "r") as f:
        current_test_content = f.read()

    prompt = f"""
    [ROLE]: Python Expert & QA Engineer
    [FILE]: src/{filename}
    [TARGET]: You MUST hit these specific lines: {missing_lines}
    
    [SOURCE CODE]:
    {source_code}

    [CURRENT TEST CODE (DOES NOT HIT TARGET)]:
    {current_test_content}

    [STRICT INSTRUCTIONS]:
    1. Import must be: 'from src.{filename.replace('.py', '')} import *'
    2. Write pytest functions that specifically input data to hit lines {missing_lines}.
    3. Return ONLY the code. No markdown, no explanations.
    """
    
    try:
        response = requests.post("http://127.0.0.1:11434/api/generate", 
                                 json={"model": MODEL, "prompt": prompt, "stream": False,"options": {
                                         "temperature": 0.8,  # Forces variety in attempts
                                         "num_predict": 1024
                                     }}, timeout=120)
        text = response.json().get("response", "").strip()
        return text.replace("```python", "").replace("```", "").strip()
    except: return ""

# --- MAIN LOOP ---
print(f"🚀 Starting Guided Generation Loop (Target: {THRESHOLD}%)")

for filename in os.listdir(SRC_DIR):
    if not filename.endswith(".py") or filename == "__init__.py":
        continue
    
    # --- SKIP LOGIC ---
    guided_test_name = f"test_guided_{filename}"
    guided_test_path = os.path.join(GUIDED_DIR, guided_test_name)
    
    if os.path.exists(guided_test_path):
        print(f"⏩ SKIPPING {filename}: Guided test already exists at {guided_test_path}")
        # Run coverage quickly just to log the current state for the report
        cov_data, _ = run_coverage([guided_test_path])
        if cov_data:
            best_cov_scores[filename] = cov_data['files'].get(os.path.join(SRC_DIR, filename), {}).get('summary', {}).get('percent_covered', 0)
        continue

    print(f"\n🔍 Processing: {filename}")
    
    # 1. Start with the Manual Test as the baseline "Champion"
    manual_path = find_manual_test(filename)
    if not manual_path:
        print(f"   ⚠️ No manual test found for {filename}. Skipping.")
        continue
    
    shutil.copy(manual_path, guided_test_path)
    
    # 2. Iterate to improve coverage
    for loop in range(MAX_LOOPS):
        cov_data, full_error = run_coverage([guided_test_path])
        
        if not cov_data:
            print(f"   ❌ Execution Error in Loop {loop+1}: {full_error[:100]}...")
            current_cov = 0
            missing = "All lines (file crashed)"
        else:
            file_stats = cov_data['files'].get(os.path.join(SRC_DIR, filename), {})
            current_cov = file_stats.get('summary', {}).get('percent_covered', 0)
            missing = file_stats.get('missing_lines', [])
            best_cov_scores[filename] = max(best_cov_scores.get(filename, 0), current_cov)

        if current_cov >= THRESHOLD:
            print(f"   ✅ Target reached: {current_cov}% coverage.")
            break
        
        print(f"   📈 Loop {loop+1}: Current Coverage {current_cov}%. Requesting AI help for lines {missing}...")
        
        # 3. AI Generation
        new_test_code = get_ai_feedback_test(filename, missing, current_cov, last_errors.get(filename, ""))
        
        # Temporary backup of the "Champion"
        shutil.copy(guided_test_path, guided_test_path + ".bak")
        
        with open(guided_test_path, "w") as f:
            f.write(new_test_code)
        
        # 4. Validation (Is the new code better?)
        new_cov_data, new_error = run_coverage([guided_test_path])
        if new_cov_data:
            new_cov = new_cov_data['files'].get(os.path.join(SRC_DIR, filename), {}).get('summary', {}).get('percent_covered', 0)
            if new_cov > current_cov:
                print(f"   🏆 SUCCESS: Improved to {new_cov:.2f}%")
                best_cov_scores[filename] = new_cov
                last_errors[filename] = "" 
                continue
        
        # If we reach here, the AI code was worse or crashed
        last_errors[filename] = new_error
        shutil.move(guided_test_path + ".bak", guided_test_path)
        print(f"   📉 REJECTED: Feedback sent to Loop {loop+2}.")

# --- FINAL REPORT ---
print("\n📊 FINAL CONSOLIDATED REPORT (STRICTLY tests_ai_guided):")
final_results, _ = run_coverage([GUIDED_DIR])
if final_results:
    for f_path, stats in final_results['files'].items():
        print(f"File: {os.path.basename(f_path)} -> {stats['summary']['percent_covered']:.2f}% Coverage")