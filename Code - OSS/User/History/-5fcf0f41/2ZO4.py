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

"""When using a loop invariant, we show three things.

1. Initialisation. It is true prior to the first iteration of the loop.
    In insertion sort, the the loop invariant in the first iteration
    is simply the first element of the array, which is trivially sorted.

2. Maintenance. If it is true before an iteration of a loop, it remains 
    true before the next iteration.
    If nums[0:idx] is sorted at the start of an iteration, the while loop
    inserts nums[idx] into the correct position within nums[0:idx], 
    ensuring nums[0:idx+1] remains sorted.

3. Termination. The loop terminates, and when it terminates, the invariant;
    usually along with the reason that the loop terminated; gives us a useful
    property that helps to show that the algorithm is correct.

Note: loop-invariant proofs are in the form of mathematical induction.
"""