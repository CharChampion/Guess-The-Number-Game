# Write a Python Program to create a Guess the number game.
# You can use different modules and functions to create this game.
# Every time the user guesses wrong, drop a hint.
# You can drop additional hints as well.
import random

answer = random.randint(1,50)
print(answer)
print("From now on enter the number you think the random number is. It is between 1 and 50.")

while True:
    i = int(input("Enter the number."))
    if i==answer:
        print("Correct, you are right.")
        break
    else:
        print("Wrong. Try Again.")
    if answer>i:
        print("Go higher.")
    else:
        print("Go lower.")





