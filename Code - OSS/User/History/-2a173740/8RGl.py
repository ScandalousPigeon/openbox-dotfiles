"""
Linear Recursion Notes
----------------------

Recursion is a technique in which a function calls itself to solve smaller instances of a problem.
Linear recursion is a specific case where each function call results in at most one recursive call.

In linear recursion, the structure of the problem allows it to be reduced step by step until a base case is reached.
Each recursive call reduces the problem size linearly (by a constant amount, typically by 1).

For example, calculating the factorial of a number n is a classic problem that can be solved using linear recursion.

Key Concepts:
-------------
1. Base Case:
   - A condition that stops the recursion.
   - Without a base case, recursion would go on indefinitely, leading to a stack overflow.

2. Recursive Case:
   - The part where the function calls itself with a smaller input.
   - Reduces the problem size towards the base case.

Example 1: Factorial using linear recursion
-------------------------------------------
The factorial of a number n is the product of all integers from 1 to n.
Factorial(n) = n * Factorial(n-1) with a base case Factorial(1) = 1

def factorial(n):
    if n == 1:
        return 1  # Base case
    else:
        return n * factorial(n - 1)  # Recursive case

Example 2: Sum of a list using linear recursion
-----------------------------------------------
We can sum the elements of a list by reducing the list size by 1 on each recursive call.

def sum_list(lst):
    if len(lst) == 0:
        return 0  # Base case: an empty list sums to 0
    else:
        return lst[0] + sum_list(lst[1:])  # Recursive case: sum the first element and recurse

Tail Recursion:
---------------
A special case of linear recursion is tail recursion, where the recursive call is the last operation in the function.
Tail recursion can be optimized by some compilers/interpreters to avoid using additional stack frames for each call.

However, Python does not optimize for tail recursion.

Example of Tail Recursion:
def tail_recursive_sum(lst, accumulator=0):
    if len(lst) == 0:
        return accumulator  # Base case: return the accumulated sum
    else:
        return tail_recursive_sum(lst[1:], accumulator + lst[0])  # Recursive case: accumulate and recurse

Conclusion:
-----------
Linear recursion is useful when a problem can be divided into smaller instances, solved independently, and combined.
The key is to ensure there is a base case that stops the recursion.
"""

# Example implementations

# Factorial function using linear recursion
def factorial(n):
    if n == 1:
        return 1  # Base case
    else:
        return n * factorial(n - 1)  # Recursive case

# Sum of a list using linear recursion
def sum_list(lst):
    if len(lst) == 0:
        return 0  # Base case
    else:
        return lst[0] + sum_list(lst[1:])  # Recursive case

# Tail-recursive sum of a list
def tail_recursive_sum(lst, accumulator=0):
    if len(lst) == 0:
        return accumulator  # Base case
    else:
        return tail_recursive_sum(lst[1:], accumulator + lst[0])  # Recursive case
