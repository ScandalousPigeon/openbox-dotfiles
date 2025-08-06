"""
Write a short program that takes as input three integers, a , b , and c, 
from the console and determines if they can be used in a correct arithmetic 
formula (in the given order), like “ a + b = c ,” “ a = b - c ,” or “ a * b = c .”
"""
def arithmetic_formula():
    print("This program determines whether three integers can be used in a correct arithmetic formula.")
    print("Please enter three integers in order. You will be prompted three times.")
    a = input("> ")
    b = input("> ")
    c = input("> ")
    if a + b == c:
        print("True")
    elif a == b + c:
        print("True")
    elif a - b == c:
        print("True")
    elif a == b - c:
        print("True")
    elif a * b == c:
        print("True")
    elif a == b * c:
        print("True")
    else:
        print("False")