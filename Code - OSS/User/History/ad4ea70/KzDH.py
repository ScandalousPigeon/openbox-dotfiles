"""
Write a Python program that can “make change.” Your program should 
take two numbers as input, one that is a monetary amount charged and 
the other that is a monetary amount given. It should then return the
number of each kind of bill and coin to give back as change for the
difference between the amount given and the amount charged. The 
values assigned to the bills and coins can be based on the monetary
system of any current or former government. Try to design your 
program so that it returns as few bills and coins as possible.
"""
""" Possible bills and coins:
5c
10c
20c
50c
$1
$2
$5
$10
$20
$50
$100
"""

def change_machine(charged, given):
    """The Australian Dollar of 2024 will be used"""
    bills_and_coins = [100, 50, 20, 10, 5, 2, 1, 0.5, 0.2, 0.1, 0.05]
    if given < charged:
        raise Exception("not enough money given")
    if given == charged:
        return 0
    change = []
    difference = given - charged
    while difference >= 0.05:
        for money in bills_and_coins:
            if difference >= money:
                difference -= money
                change.append(money)
                break
    return f"5c: {change.count(0.05)}\n10c: {change.count(0.1)}\n20c: {change.count(0.2)}\n50c: {change.count(0.5)}\n$1: {change.count(1)}\n$2: {change.count(2)}\n$5: {change.count(5)}\n$10: {change.count(10)}\n$20: {change.count(20)}\n$50: {change.count(50)}\n$100: {change.count(100)}"

print(change_machine(325.30, 624.20))

# below is a better implementation, it improves on several things
def change_machine_2(charged, given):
    """The Australian Dollar of 2024 will be used."""
    # Define bills and coins in cents to avoid floating-point issues
    bills_and_coins = [10000, 5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5]
    labels = ["$100", "$50", "$20", "$10", "$5", "$2", "$1", "50c", "20c", "10c", "5c"]

    # Convert to cents
    charged = round(charged * 100)
    given = round(given * 100)

    if given < charged:
        raise ValueError("Not enough money given.")
    if given == charged:
        return "No change needed."

    # Calculate difference in cents
    difference = given - charged
    change = {}

    # Calculate each denomination
    for i, bill in enumerate(bills_and_coins):
        count = difference // bill
        if count > 0:
            change[labels[i]] = count
            difference -= count * bill

    return change
