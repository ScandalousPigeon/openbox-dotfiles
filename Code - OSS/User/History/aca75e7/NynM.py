"""
Write a Python program that outputs all possible strings formed by using
the characters c, a, t, d, o and g exactly once.
"""
import itertools

def permutations(catdog):
    catdog_split = [letter for letter in catdog]
    permutations = list(itertools.permutations(catdog_split))
    return ["".join(permutation) for permutation in permutations]

print(permutations("catdog"))