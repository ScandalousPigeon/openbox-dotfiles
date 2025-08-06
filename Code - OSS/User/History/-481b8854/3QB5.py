# Bubble Sort Algorithm in Python
# ===============================

# Bubble sort is one of the simplest sorting algorithms.
# It works by repeatedly swapping adjacent elements if they are in the wrong order.
# This process continues until the list is sorted.

# Characteristics:
# - Comparison-based sorting algorithm.
# - Time Complexity:
#   - Best Case: O(n) when the list is already sorted.
#   - Average and Worst Case: O(n^2).
# - Space Complexity: O(1) (in-place sorting).
# - Stable sort (maintains the relative order of equal elements).

# How Bubble Sort Works:
# - Starting from the beginning of the list, compare each pair of adjacent items.
# - If they are in the wrong order, swap them.
# - After each pass, the largest unsorted element "bubbles up" to its correct position at the end of the list.
# - Repeat the process for the remaining elements.

# Implementation of Bubble Sort
def bubble_sort(arr):
    """
    Sorts a list in ascending order using the bubble sort algorithm.
    
    Parameters:
    - arr: list of comparable items
    
    Returns:
    - None (the list is sorted in place)
    """
    n = len(arr)
    for i in range(n):
        # Track if any swaps happen; if not, the list is sorted
        swapped = False
        # Last i elements are already in place
        for j in range(0, n - i - 1):
            # Compare adjacent elements
            if arr[j] > arr[j + 1]:
                # Swap if elements are in the wrong order
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        # If no swaps occurred, the list is sorted
        if not swapped:
            break

# Example Usage
if __name__ == "__main__":
    data = [64, 34, 25, 12, 22, 11, 90]
    print("Original list:")
    print(data)
    
    bubble_sort(data)
    
    print("Sorted list:")
    print(data)
