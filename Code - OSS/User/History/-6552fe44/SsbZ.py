"""
Give a single command that computes the sum from Exercise R-1.4, relying 
on Python's comprehension syntax and the built-in sum function.
"""
def sum_of_squares(n):
    return sum([num ** 2 for num in range(1, n)])

print(sum_of_squares(5))
