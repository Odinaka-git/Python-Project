import random


def roll_dice(n):
    return [random.randint(1, 6) for _ in range(n)]


count = 0

while True:
    option = input("Roll the dice? (y/n): ").strip().lower()

    if not option:
        print("Invalid choice!")
        continue

    if option[0] == 'y':
        number = input("How many dice do you want to roll?: ").strip()

        if number.isdigit():
            n = int(number)
            count += 1

            results = roll_dice(n)
            print(f"({', '.join(map(str, results))})")
            print(f"Number of rolls: {count}")

        else:
            print("That is not a number.")

    elif option[0] == 'n':
        print("Thanks for playing")
        break

    else:
        print("Invalid choice!")
