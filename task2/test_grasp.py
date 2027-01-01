
from grasp import grasp_success

# Test 1: Successful grasp
assert grasp_success(0.025, [0.08, 0.09, 0.085])

# Test 2: Failed grasp
assert not grasp_success(0.025, [0.09, 0.04, 0.025])

# Test 3: Empty samples
assert not grasp_success(0.025, [])

print("All 3 evaluator tests passed!")
