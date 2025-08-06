"""Demonstrate how to use Python's list comprehension syntax to produce the list [0, 2, 6, 12, 20, 30, 42, 56, 72, 90]."""

lst = [(num - 1) + num * 2 for num in range(10)]
print(lst)