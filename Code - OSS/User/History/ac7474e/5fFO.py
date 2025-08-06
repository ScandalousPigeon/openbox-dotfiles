"""
Write a short Python program that takes two arrays a and b of length n storing int values, and 
returns the dot product of a and b. That is, it returns an array c of length n such that 
c [ i ] = a [ i ] · b [ i ] , for i = 0 , . . . , n - 1.
"""
def dot(arr1, arr2):
    if len(arr1) != len(arr2):
        raise Exception("arrays are of different length")
    return [i * j for i, j in zip(arr1, arr2)]

print(dot([1,2,3,4], [1,2,3,4]))