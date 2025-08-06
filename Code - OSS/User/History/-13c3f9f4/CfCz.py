# Heap Sort Algorithm in Python
# =============================

# Heap sort is a comparison-based sorting algorithm that uses a binary heap data structure.
# It's an in-place algorithm but not a stable sort.
# Heap sort is widely used because of its efficiency and simplicity.

# Characteristics:
# - Time Complexity:
#   - Best, Average, and Worst Case: O(n log n)
# - Space Complexity: O(1) (in-place sorting)
# - Not a stable sort (does not maintain the relative order of equal elements)
# - Not adaptive (performance does not improve for partially sorted data)

# How Heap Sort Works:
# - Build a max heap (for ascending order sort) from the input data.
# - The largest item is stored at the root of the heap.
# - Swap the root with the last item of the heap.
# - Reduce the heap size by one and heapify the root element to maintain the max heap property.
# - Repeat the above steps until the heap size is greater than one.

# Implementation of Heap Sort
def heap_sort(arr):
    """
    Sorts a list in ascending order using the heap sort algorithm.

    Parameters:
    - arr: list of comparable items

    Returns:
    - None (the list is sorted in place)
    """
    n = len(arr)

    # Build a max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # Extract elements one by one
    for i in range(n - 1, 0, -1):
        # Swap current root (largest value) with the end element
        arr[i], arr[0] = arr[0], arr[i]
        # Heapify the reduced heap
        heapify(arr, i, 0)

def heapify(arr, n, i):
    """
    Ensures the subtree rooted at index i is a max heap.

    Parameters:
    - arr: list of items
    - n: size of the heap
    - i: index of the root element of the subtree

    Returns:
    - None (modifies the list in place)
    """
    largest = i       # Initialize largest as root
    left = 2 * i + 1  # Left child index
    right = 2 * i + 2 # Right child index

    # See if left child exists and is greater than root
    if left < n and arr[left] > arr[largest]:
        largest = left

    # See if right child exists and is greater than current largest
    if right < n and arr[right] > arr[largest]:
        largest = right

    # Change root if needed
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]  # Swap
        # Heapify the root.
        heapify(arr, n, largest)

# Example Usage
if __name__ == "__main__":
    data = [12, 11, 13, 5, 6, 7]
    print("Original list:")
    print(data)

    heap_sort(data)

    print("Sorted list:")
    print(data)
