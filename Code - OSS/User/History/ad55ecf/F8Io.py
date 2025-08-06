"""
Write a Python program that can simulate a simple calculator, 
using the console as the exclusive input and output device. 
That is, each input to the calculator, be it a number, like 
12.34 or 1034 , or an operator, like + or = , can be done on
a separate line. After each such input, you should output to
the Python console what would be displayed on your calculator.
"""
def simple_calculator():
    while True:
        try:
            print("Welcome to my Crappy Calculator.")
            print("Please enter a calculation, and press CTRL + D to exit.")
            ask = input("> ")
            print(f"    {eval(ask)}")

        except (SyntaxError, NameError, TypeError, ZeroDivisionError) as e:
            print("Invalid expression.")
            
        except EOFError:
            print("Exiting loop.")
            break

if __name__ == "__main__":
    simple_calculator()