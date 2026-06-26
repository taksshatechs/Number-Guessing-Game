import random

def play():
    print("=" * 35)
    print("   🎯 Number Guessing Game")
    print("=" * 35)

    while True:
        number = random.randint(1, 100)
        attempts = 0
        print("\nI'm thinking of a number between 1 and 100.")

        while True:
            try:
                guess = int(input("Your guess: "))
                attempts += 1
                if guess < number:
                    print("Too low! Try again.")
                elif guess > number:
                    print("Too high! Try again.")
                else:
                    print(f"\n✅ Correct! You got it in {attempts} attempt(s)!")
                    break
            except ValueError:
                print("Please enter a valid number.")

        again = input("\nPlay again? (yes/no): ").strip().lower()
        if again != 'yes':
            print("Thanks for playing! Goodbye.")
            break

if __name__ == "__main__":
    play()
