"""
Write a short Python function that takes a positive integer n and returns
the sum of the squares of all the odd positive integers smaller than n.
"""
def sum_of_odd_squares(n):
    return sum(num ** 2 for num in range(1, n) if num % 2 == 1)

print(sum_of_odd_squares(5))
