import random

while True:

    print("\n" + "=" * 40)
    print("      NUMBER GUESSING GAME")
    print("=" * 40)

    print("\nSelect Difficulty Level")
    print("1. Easy (1 - 50)")
    print("2. Medium (1 - 100)")
    print("3. Hard (1 - 200)")

    choice = int(input("Enter your choice (1/2/3): "))

    if choice == 1:
        max_number = 50
        print("\nYou selected Easy Mode.")
    elif choice == 2:
        max_number = 100
        print("\nYou selected Medium Mode.")
    elif choice == 3:
        max_number = 200
        print("\nYou selected Hard Mode.")
    else:
        print("\nInvalid choice! Medium Mode selected.")
        max_number = 100

    secret_number = random.randint(1, max_number)

    print(f"\nI have selected a number between 1 and {max_number}.")
    print("Try to guess it!")

    attempts = 0

    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("📉 Too Low! Try again.")
        elif guess > secret_number:
            print("📈 Too High! Try again.")
        else:
            print("\n🎉 Congratulations!")
            print(f"You guessed the number in {attempts} attempt(s).")
            break

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("\n👋 Thanks for playing!")
        break