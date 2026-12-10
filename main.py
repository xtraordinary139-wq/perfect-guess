"""A beginner number guessing game."""

import random

secret_number = random.randint(1, 100)
attempts = 0

print("Perfect Guess")
print("Guess the number from 1 to 100.")

while True:
    try:
        guess = int(input("Your guess: "))
    except ValueError:
        print("Please enter a whole number.")
        continue

    attempts += 1

    if guess < secret_number:
        print("Higher number please.")
    elif guess > secret_number:
        print("Lower number please.")
    else:
        print(f"Congratulations! You guessed it in {attempts} attempts.")
        break

