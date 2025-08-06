# Selection Sort Algorithm in Python
# ==================================

# Selection sort is a simple comparison-based sorting algorithm.
# It divides the list into two parts: the sorted part at the left end and the unsorted part at the right end.
# Initially, the sorted part is empty, and the unsorted part is the entire list.

# Characteristics:
# - Comparison-based sorting algorithm.
# - Time Complexity:
#   - Best, Average, and Worst Case: O(n²).
# - Space Complexity: O(1) (in-place sorting).
# - Not a stable sort (does not maintain the relative order of equal elements by default).
# - Does not adapt to the initial order of elements.

# How Selection Sort Works:
# - Find the minimum (or maximum) element from the unsorted part and swap it with the leftmost unsorted element.
# - Move the boundary of the unsorted part one element to the right.
# - Repeat the process until the entire list is sorted.

# Implementation of Selection Sort
def selection_sort(arr):
    """
    Sorts a list in ascending order using the selection sort algorithm.
    
    Parameters:
    - arr: list of comparable items
    
    Returns:
    - None (the list is sorted in place)
    """
    n = len(arr)
    for i in range(n):
        # Assume the minimum is the first element
        min_idx = i
        # Iterate over the unsorted elements
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        # Swap the found minimum element with the first unsorted element
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

# Example Usage
if __name__ == "__main__":
    data = [64, 25, 12, 22, 11]
    print("Original list:")
    print(data)
    
    selection_sort(data)
    
    print("Sorted list:")
    print(data)
