"""
Write a Python program that repeatedly reads lines from standard input
until an EOFError is raised, and then outputs those lines in reverse order
(a user can indicate end of input by typing ctrl-D).
"""
def reverse_lines():
    print("Please enter some lines. Press CTRL + D to end.")
    input_lines = []
    while True:
        try:
            ask = input("> ")
            input_lines.append(ask)
        except EOFError:
            print("Exiting loop.")
            input_lines.reverse()
            for line in input_lines:
                print(line)
            break

if __name__ == "__main__":
    reverse_lines()