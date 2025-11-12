import random

def roll_dice():
    print("🎲 Welcome to the Dice Rolling Simulator! 🎲")
    while True:
        input("Press Enter to roll the dice...")
        dice = random.randint(1, 6)
        print(f"\nYou rolled a {dice}!\n")

        play_again = input("Roll again? (y/n): ").lower()
        if play_again != 'y':
            print("Thanks for playing! Goodbye!")
            break

if __name__ == "__main__":
    roll_dice()

