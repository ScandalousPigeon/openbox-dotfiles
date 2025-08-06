"""
The birthday paradox says that the probability that two
people in a room will have the same birthday is more 
than half, provided n , the number of people in the room, 
is more than 23. This property is not really a paradox, 
but many people ﬁnd it surprising. Design a Python program
that can test this paradox by a series of experiments on 
randomly generated birthdays, which test this paradox for
n = 5 , 10 , 15 , 20 , . . . , 100.
"""
import random
def birthday_paradox():
    """
    Experiment to test the birthday paradox, which states that
        the probability that two people in a room will have 
        the same birthday is more than half, provided n > 23.
    Runs tests for n = 5, 10, 15, 20, ..., 100.
    100 tests are run for each n. Each test involves generating
        an n number of random birthdays (represented by an int
        1 <= n <= 365), and then checking if there are duplicates
        in the resulting list.
    """
    results = {x: False for x in range(5, 101, 5)}
    for n in results:
        tests = 0
        positives = 0
        while tests < 100:
            random_birthdays = random.choices(range(1, 366), k=n)
            if len(random_birthdays) != len(set(random_birthdays)):
                # then duplicates exist
                positives += 1
            tests += 1
        probability = positives / tests
        if probability >= 0.5:
            results[n] = True
    print("The following dictionary presents results of a birthday paradox experiment.")
    print("The key represents the number of people in the room.")
    print("The value represents whether or not there was a 50% chance that two had the same birthday.")
    print(results)

if __name__ == "__main__":
    birthday_paradox()