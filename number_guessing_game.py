import random


def get_int(prompt):
    while True:
        value = input(prompt).strip()
        if value.isdigit():
            return int(value)
        print("Please enter a valid number")


# Get valid min and max
while True:
    min_val = get_int("Choose a minimum for the generated number: ")
    max_val = get_int("Choose a maximum for the generated number: ")

    if min_val < max_val:
        break
    print("Minimum must be less than maximum")

# Generate number
number = random.randint(min_val, max_val)
max_attempts = 10

# Guessing loop
for attempt in range(1, max_attempts + 1):
    guess = get_int(f"Guess a number between {min_val} and {max_val}: ")

    if guess > number:
        print("Too high!")
    elif guess < number:
        print("Too low!")
    else:
        print("Congratulations! You guessed the number")
        print(f"Your best score was {attempt}")
        break
else:
    print(f"Out of attempts! The correct number was {number}")
