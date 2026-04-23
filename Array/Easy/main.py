# 1. Largest Element in an Array

def largest_element(arr):
    if not arr:
        return None  # Return None for an empty array

    largest = arr[0]  # Initialize largest with the first element

    for num in arr:
        if num > largest:
            largest = num  # Update largest if current number is greater

    return largest


#2. Second Largest Element in an Array

def second_largest_element(arr):
    if len(arr) < 2:
        return None  # Return None if there are less than 2 elements

    largest = second_largest = float('-inf')  # Initialize to negative infinity

    for num in arr:
        if num > largest:
            second_largest = largest  # Update second largest before updating largest
            largest = num
        elif largest > num > second_largest:
            second_largest = num  # Update second largest if current number is between largest and second largest

    return second_largest if second_largest != float('-inf') else None  # Return None if there is no second largest element


# 3. Check if Array is Sorted

def is_sorted(arr):
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False  # Return False if any element is greater than the next one
    return True  # Return True if the array is sorted


# 4. Remove Duplicates from an Array

