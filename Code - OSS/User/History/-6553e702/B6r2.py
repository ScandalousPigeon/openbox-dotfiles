"""
Write a short Python function, minmax(data), that takes a sequence of one or more numbers, and
returns the smallest and largest numbers, in the form of a tuple of length two. Do not use the 
built-in functions min or max in implementing your solution.
"""
def minmax(data):
    minimum = float("inf")
    maximum = float("-inf")
    for num in data:
        if num < minimum:
            minimum = num
        if num > maximum:
            maximum = num
    return (minimum, maximum)

print(minmax([1, 2, 3, 4, 5, 66]))