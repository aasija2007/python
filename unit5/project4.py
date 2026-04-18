import random

def dice_game():
    print("Welcome to Dice Game")
    
    while True:
        input("Press Enter to roll the dice...")
        
        # Player roll
        player = random.randint(1, 6)
        print("You rolled:", player)
        
        # Computer roll
        computer = random.randint(1, 6)
        print("Computer rolled:", computer)
        
        # Result
        if player > computer:
            print("You win!")
        elif player < computer:
            print("Computer wins!")
        else:
            print("It's a tie!")
        
        # Play again
        choice = input("Play again? (yes/no): ")
        if choice.lower() != "yes":
            print("Game Over")
            break

# Start the game
dice_game()