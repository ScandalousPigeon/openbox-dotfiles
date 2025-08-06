"""
A loop invariant is a condition that holds true before and 
after each iteration of a loop. It helps reason about the 
correctness of an algorithm by ensuring that certain properties
are maintained throughout the execution of the loop. This 
concept is useful in proving the correctness of algorithms, 
particularly in sorting or searching. Example below.
"""

def insertion_sort(nums):
    for idx in range(len(nums)):
        j = idx
        # Loop Invariant: Before each iteration of the while loop, nums[0:idx] is sorted
        while j > 0 and nums[j - 1] > nums[j]:
            nums[j], nums[j - 1] = nums[j - 1], nums[j]
            j -= 1

    # After the loop, the entire array nums[0:len(nums)] is sorted
    return nums

# Example usage:
nums = [5, 2, 9, 1, 5, 6]
sorted_nums = insertion_sort(nums)
print(sorted_nums)
