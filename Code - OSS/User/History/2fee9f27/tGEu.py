# Insertion Sort Algorithm in Python
# ==================================

# Insertion sort is a simple sorting algorithm that builds the final sorted array one item at a time.
# It is much less efficient on large lists than more advanced algorithms such as quicksort, heapsort, or mergesort.

# Characteristics:
# - Comparison-based sorting algorithm.
# - Time Complexity:
#   - Best Case: O(n) when the list is already sorted.
#   - Average and Worst Case: O(n^2).
# - Space Complexity: O(1) (in-place sorting).
# - Stable sort (maintains the relative order of equal elements).

# How Insertion Sort Works:
# - The algorithm divides the list into a sorted and an unsorted part.
# - It iterates through the list, and for each element, it inserts it into its correct position in the sorted part.
# - This is done by comparing the current element with the elements in the sorted part and shifting those that are larger to make space for insertion.

# Implementation of Insertion Sort
def insertion_sort(arr):
    """
    Sorts a list in ascending order using the insertion sort algorithm.
    
    Parameters:
    - arr: list of comparable items
    
    Returns:
    - None (the list is sorted in place)
    """
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        # Move elements of arr[0..i-1], that are greater than key,
        # to one position ahead of their current position
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

# Example Usage
if __name__ == "__main__":
    data = [12, 11, 13, 5, 6]
    print("Original list:")
    print(data)
    
    insertion_sort(data)
    
    print("Sorted list:")
    print(data)
