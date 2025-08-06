"""
Write a short Python function, is_even(k) , that takes an integer value and returns True if k is even, and False otherwise.
However, your function cannot use the multiplication, modulo, or division operators.
"""
"""
def is_even(k):
    if k == 0:
        return True
    if k == 1 or k == -1:
        return False
    return is_even(k - 2)
"""

def is_even(k):
    # much more efficient version
    return (k & 1) == 0
