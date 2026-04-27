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

def remove_duplicate(arr):
    result = []
    for item in arr:
        if item not in result:
            result.append(item)  
    return result


# 5. Left Rotate an Array by One place

def left_rotate(arr):
    if not arr:
        return arr  # Return the empty array if input is empty

    first_element = arr[0]  # Store the first element
    for i in range(1, len(arr)):
        arr[i - 1] = arr[i]  # Shift elements to the left
    arr[-1] = first_element  # Place the first element at the end

    return arr


# 6. Left Rotate an Array by D places

def left_rotate_d(arr, d):
    n = len(arr)
    if n == 0:
        return arr  # Return the empty array if input is empty

    d = d % n  # Handle cases where d is greater than n
    return arr[d:] + arr[:d]  # Rotate the array by slicing and concatenating

# 7. Move zeros to the end of an array

def move_zeros(arr):
    non_zero_index = 0  # Pointer for the position of the next non-zero element

    for i in range(len(arr)):
        if arr[i] != 0:
            arr[non_zero_index] = arr[i]  # Move non-zero element to the front
            non_zero_index += 1  # Increment the non-zero index

    for i in range(non_zero_index, len(arr)):
        arr[i] = 0  # Fill the remaining positions with zeros

    return arr

# 8. Linear Search in an Array

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i  # Return the index of the target element
    return -1  # Return -1 if the target element is not found