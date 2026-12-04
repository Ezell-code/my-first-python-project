"""Number guessing game - my first Python project on GitHub."""

import random


def play():
    secret = random.randint(1, 100)
    tries = 0
    print("I'm thinking of a number between 1 and 100.")

    while True:
        guess = input("Your guess: ").strip()
        if not guess.isdigit():
            print("Please type a whole number.")
            continue

        tries += 1
        number = int(guess)
        if number < secret:
            print("Too low!")
        elif number > secret:
            print("Too high!")
        else:
            print(f"You got it in {tries} tries!")
            return tries


def main():
    best = None
    while True:
        tries = play()
        if best is None or tries < best:
            best = tries
            print("New best score!")
        print(f"Best so far: {best} tries")

        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
