def bubble_sort(nums):
    """
    Bubble sort, the worst sorting algorithm

    Takes a list, nums, and compares adjacent elements,
    swapping them until the list is fully sorted.

    Time complexity of O(n^2).
    Best case n (pre-sorted), worst case n^2.
    """
    swapping = True
    end = len(nums)
    while swapping:
        swapping = False
        for i in range(1, end):
            if nums[i-1] > nums[i]:
                nums[i-1], nums[i] = nums[i], nums[i-1]
                swapping = True
        end -= 1

    return nums
