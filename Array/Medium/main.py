# 1. Two Sum

def two_sum(nums, target):
    num_to_index = {}  # Dictionary to store the index of each number

    for index, num in enumerate(nums):
        complement = target - num  # Calculate the complement

        if complement in num_to_index:
            return [num_to_index[complement], index]  # Return indices of the two numbers

        num_to_index[num] = index  # Store the index of the current number

    return None  # Return None if no solution is found