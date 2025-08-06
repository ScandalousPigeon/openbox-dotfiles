"""
Write a short Python function that takes a sequence of integer values and determines 
if there is a distinct pair of numbers in the sequence whose product is odd.
"""
def odd_pair_exists(array):
    for i in range(len(array) - 1):
        for j in range(i + 1, len(array)):
            if (i * j) % 2 == 1:
                return True
    return False


print(odd_pair_exists([1, 2, 3, 4, 5]))