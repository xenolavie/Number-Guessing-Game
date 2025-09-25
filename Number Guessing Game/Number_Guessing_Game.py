import random
print("Welcome to Cody's Number Guessing Game!")
while True:
    secret_number = random.randint(1, 100)
    while True:
        try:
            guess = int(input("Guess a number between 1 and 100: "))
            break
        except ValueError:
            print("----- Please enter a whole number -----")
    while guess != secret_number:
        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        while True:
            try:
                guess = int(input("Try again:"))
                break
            except ValueError:
                print("----- Please enter a whole number -----")

    print("Congratulations! You've guessed the number:", secret_number)

    play_again = input("Do you want to play again? (Yes/No): ").lower()
    if play_again != "yes":
        print("Thank you for playing Cody's Number Guessing Game!")
        break