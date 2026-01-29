
import pytest
from src.average_mean import mean, AverageMean  # Assuming there's a class named AverageMean in the same module as 'mean' function.

def test_empty_list():
    with pytest.raises(ValueError):
        assert not mean([])
    
def test_single_element():
    num = 10
    result = mean([num])
    assert abs((num - result) / num) < 1e-6, f"Expected {num} to be within tolerance of the computed average."

def test_all_elements_equal():
    val = 5.5
    numbers = [val] * 5
    expected_mean = val
    assert mean(numbers) == pytest.approx(expected_mean), "Expected all elements to be equal and have the same average."

def test_mixed_elements():
    nums = [1, 2, 3]
    with open('./data/sample-average-input-output-files') as f:
        inputs = json.load(f)
    
    for input_line in inputs['test_cases'][:5]: # Limit to first few test cases (boundary condition).
        expected_mean = mean([int(x) for x in input_line]) 
        assert pytest.approx(expected_mean, abs=1e-6) == AverageMean(input_line).calculate(), f"Expected to find average of {input_line} equal to approximate expected value."
