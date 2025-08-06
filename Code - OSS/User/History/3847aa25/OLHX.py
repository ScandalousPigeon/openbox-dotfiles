def insertion_sort(nums):
    """
    Insertion sort algorithm.

    Commonly compared to deck of cards.

    

    Time complexity: O(n^2)
    """
    for idx in range(len(nums)):
        j = idx
        while j > 0 and nums[j-1] > nums[j]:
            nums[j], nums[j-1] = nums[j-1], nums[j]
            j -= 1

    return nums