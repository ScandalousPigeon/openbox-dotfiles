"""
Write a short Python function that takes a string s, representing a sentence,
and returns a copy of the string with all punctuation removed. For example, 
if given the string "Let's try, Mike.", this function would return "Lets try Mike".
"""
def no_punc(s):
    alphabet = [chr(i) for i in range(97, 123)]
    new_sentence = ""
    for ch in s:
        if ch.lower() in alphabet or ch == " ":
            new_sentence += ch
    return new_sentence

print(no_punc("Let's try, Mike."))