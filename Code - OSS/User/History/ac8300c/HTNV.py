"""Write a short Python function that counts the number of vowels in a given character string."""
def num_vowels(string):
    total = 0
    for ch in string:
        if ch in "aeiou":
            total += 1
    return total