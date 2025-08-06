"""
A common punishment for school children is to write out a sentence multiple times. 
Write a Python stand-alone program that will write out the following sentence one 
hundred times: “I will never spam my friends again.” Your program should number 
each of the sentences and it should make eight different random-looking typos.
"""
import random

def punishment():
    line = "I will never spam my friends again."
    random_numbers = random.sample(range(1, 101), 8)
    for i in range(100):
        if i in random_numbers:
            random_index = random.randint(0, len(line) + 1)
            line_copy = line
            line_copy = line_copy[:random_index] + random.choice("abcdefghijklmnopqrstuvwyz") + line_copy[random_index + 1:]
            print(line_copy)
        else:
            print(line)

if __name__ == "__main__":
    punishment()