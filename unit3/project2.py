secret_number = 25

print("Welcome to the Number Guessing Game!")
print("Guess the number between 1 and 50")

attempts = 0

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess < secret_number:
        print("Too low! Try again.")

    elif guess > secret_number:
        print("Too high! Try again.")

    else:
        print("Congratulations! You guessed it correctly!")
        print("Total attempts:", attempts)
        break