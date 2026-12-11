'''
Q: Write a program that randomly generates
a number between 1 and 100. The user has to guess
the number, and the program will give feedback if the
guess is too high or too low.

Task 2: Number Guessing Game

Use the random module to generate a random number.
Give the user multiple attempts to guess the number.
Provide appropriate feedback (e.g.,

"Too high" or "Too

low").
Exit the game if the user guesses correctly or after a
maximum number of attempts.

Objectives:'''

import random
number=random.randint(1,100)
max_attempts=7
attempts=0
while True:
    attempts+=1
    user_input=int(input("Guess the number between 1 to 100: "))
    if user_input>number:
        print("Number is too high")   
    elif user_input<number:
        print("Number is too low")
    elif user_input==number:
        print("Correct Guess!")
        print(f"Your number was {number} !")
    if attempts==max_attempts:
        print("You cant attempt more!")
        print(f"Your number was {number} !")
        exit()    

print("Thanks for playing the game")

