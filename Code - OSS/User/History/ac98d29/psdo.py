"""
In Section 1.8, we provided three different implementations of a generator
that computes factors of a given integer. The third of those implementations, 
from page 41, was the most efﬁcient, but we noted that it did not yield the 
factors in increasing order. Modify the generator so that it reports factors 
in increasing order, while maintaining its general performance advantages.
"""

def factors(n):
    k = 1
    large_factors = []  # To store the larger factors temporarily
    while k * k < n:
        if n % k == 0:
            yield k               # Yield the smaller factor
            if k != n // k:       # Avoid duplicates if k * k == n
                large_factors.append(n // k)  # Collect the larger factor
        k += 1
    if k * k == n:
        yield k  # Yield the square root factor if n is a perfect square
    for factor in reversed(large_factors):
        yield factor  # Yield the larger factors in increasing order

print([i for i in factors(100)])