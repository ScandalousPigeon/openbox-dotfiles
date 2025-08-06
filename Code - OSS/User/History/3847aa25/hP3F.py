def insertion_sort(nums):
    """
    Insertion sort algorithm.

    Commonly compared to deck of cards.

    Pseudocode:

        for i = 2 to n
            key = A[i]
            // Insert A[i] into the sorted subarray A[1:i - 1]
            j = i - 1
            while j > 0 and A[j] > key
                A[j + 1] = A[j]
                j = j + 1
            A[j + 1] = key

    Time complexity: O(n^2)

    Below implementation doesn't strictly follow pseudocode.
    """
    for idx in range(len(nums)):
        j = idx
        while j > 0 and nums[j-1] > nums[j]:
            nums[j], nums[j-1] = nums[j-1], nums[j]
            j -= 1

    return nums