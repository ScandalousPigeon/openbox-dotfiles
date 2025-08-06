"""
Write a Python function that takes a sequence of numbers and determines
if all the numbers are different from each other (that is, they are distinct).
"""
def unique(array):
    seen = []
    for num in array:
        if num not in seen:
            seen.append(num)
        else:
            return False
    return True

