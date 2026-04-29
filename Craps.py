import random

WIN_SUMS = [7, 11]
LOSE_SUMS = [2, 3, 12]


def roll_dice():
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    total = die1 + die2
    print(f"You rolled {die1} + {die2} = {total}")
    return total


def play_game():
    print("\n -New Game- ")

    total = roll_dice()

    # First roll
    if total in WIN_SUMS:
        print("You made the point! You win!")
        return
    elif total in LOSE_SUMS:
        print("Craps! You lose!")
        return

    goal = total
    print(f"Your goal is {goal}")

    while True:
        total = roll_dice()

        if total == goal:
            print("You made the point! You win!")
            return
        elif total == 7:
            print("Seven out! You lose!")
            return


def ask_to_play_again():
    while True:
        choice = input("Play again? (y/n): ").lower()

        if choice == "y":
            return True
        elif choice == "n":
            return False
        else:
            print("Please enter 'y' or 'n'")


def main():
    print("Welcome to Craps!")

    while True:
        play_game()

        if not ask_to_play_again():
            print("Goodbye!")
            break


main()