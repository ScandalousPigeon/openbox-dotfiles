# Merge Sort Algorithm in Python
# ==============================

# Merge sort is an efficient, general-purpose, comparison-based sorting algorithm.
# It is a divide and conquer algorithm that was invented by John von Neumann in 1945.

# Characteristics:
# - Time Complexity: O(n log n) for best, average, and worst cases.
# - Space Complexity: O(n) auxiliary space.
# - Stable sort (maintains the relative order of equal elements).
# - Not an in-place sorting algorithm (requires additional memory).

# How Merge Sort Works:
# - Divide: Split the list into two halves.
# - Conquer: Recursively sort each half.
# - Combine: Merge the two sorted halves into one sorted list.

# Implementation of Merge Sort
def merge_sort(arr):
    """
    Sorts a list in ascending order using the merge sort algorithm.

    Parameters:
    - arr: list of comparable items

    Returns:
    - A new sorted list containing the same elements as arr.
    """
    if len(arr) <= 1:
        return arr

    # Divide the list into two halves
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    # Merge the sorted halves
    return merge(left_half, right_half)

def merge(left, right):
    """
    Merges two sorted lists into one sorted list.

    Parameters:
    - left: sorted list
    - right: sorted list

    Returns:
    - Merged sorted list containing all elements from left and right.
    """
    merged = []
    i = j = 0

    # Compare elements from left and right lists and collect them in order
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # Collect any remaining elements from left or right list
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

# Example Usage
if __name__ == "__main__":
    data = [38, 27, 43, 3, 9, 82, 10]
    print("Original list:")
    print(data)

    sorted_data = merge_sort(data)

    print("Sorted list:")
    print(sorted_data)
