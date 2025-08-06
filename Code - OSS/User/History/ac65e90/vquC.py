"""
Python's random module includes a function shuﬄe(data) that accepts a list of elements 
and randomly reorders the elements so that each possible order occurs with equal probability. 
The random module includes a more basic function randint(a, b) that returns a uniformly 
random integer from a to b (including both endpoints). Using only the randint function, 
implement your own version of the shuﬄe function.
"""
import random

def shuffle(data):
    data_copy = data.copy()
    shuffled_data = []
    while data_copy:
        index = random.randint(0, len(data_copy) -1)
        x = data_copy.pop(index)
        shuffled_data.append(x)

    return shuffled_data

print(shuffle([1,2,3,4,5,6]))