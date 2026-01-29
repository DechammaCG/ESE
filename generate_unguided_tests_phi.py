import os
import subprocess
import requests
import json

SRC_DIR = "src"
OUTPUT_DIR = "tests_ai_unguided_phi"
MODEL = "phi3:mini" 

os.makedirs(OUTPUT_DIR, exist_ok=True)

def get_ai_response(prompt):
    """Calls Ollama local API"""
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }
    response = requests.post(url, json=payload)
    return response.json().get("response", "")

def clean_code(ai_text):
    """Extracts only the code block from AI response"""
    if "```python" in ai_text:
        return ai_text.split("```python")[1].split("```")[0]
    elif "```" in ai_text:
        return ai_text.split("```")[1].split("```")[0]
    return ai_text

# Process each file
for filename in os.listdir(SRC_DIR):
    if filename.endswith(".py") and filename != "__init__.py":
        output_name = f"test_ai_unguided_{filename}"
        output_path = os.path.join(OUTPUT_DIR, output_name)
        
        if os.path.exists(output_path):
            print(f"⏩ SKIPPING {filename}: Unguided test already exists at {output_path}")
            continue
        
        print(f"🤖 Generating Unguided AI tests for: {filename}...")
        
        with open(os.path.join(SRC_DIR, filename), "r") as f:
            source_code = f.read()

        # The "Unguided" Prompt
        prompt = f"""
                Act as a professional QA engineer. Write a complete pytest suite for the following Python code.

                [STRICT CONSTRAINTS]:
                1. Do NOT hallucinate: Only test functions and classes that are explicitly defined in the provided source code.
                2. Ensure all imports are correct. Use exactly: 'from src.{filename.replace('.py', '')} import *'
                3. Focus on testing all logic branches, edge cases, and boundary conditions.
                4. Return ONLY the Python code. No markdown, no explanations.
        
        CODE:
        {source_code}
        """

        raw_response = get_ai_response(prompt)
        test_code = clean_code(raw_response)

        output_path = os.path.join(OUTPUT_DIR, f"test_ai_unguided_{filename}")
        with open(output_path, "w") as f:
            f.write(test_code)

print("\n✅ All Unguided AI tests generated in 'tests_ai_unguided/'")