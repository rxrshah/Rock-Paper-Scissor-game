import random

def get_choice_name(choice):
    """Return the name of the choice number."""
    return {1: "Rock", 2: "Paper", 3: "Scissors"}.get(choice, None)

def decide_winner(user, computer):
    """Return the result of the match."""
    if user == computer:
        return "DRAW"

    winning_cases = {
        (1, 3),  # Rock beats Scissors
        (2, 1),  # Paper beats Rock
        (3, 2)   # Scissors beats Paper
    }

    return "USER" if (user, computer) in winning_cases else "COMPUTER"

print("""
=========================================
   ROCK  PAPER  SCISSORS – Python Game
=========================================

Winning Rules:
• Rock vs Paper → Paper wins
• Rock vs Scissors → Rock wins
• Paper vs Scissors → Scissors wins
""")

while True:
    print("\nChoose your option:")
    print("1 - Rock")
    print("2 - Paper")
    print("3 - Scissors")

    # Validate user input
    while True:
        try:
            choice = int(input("\nEnter your choice: "))
            if choice in [1, 2, 3]:
                break
            else:
                print("Invalid input!! Choose 1, 2, or 3.")
        except ValueError:
            print("Please enter a number only!")

    user_choice_name = get_choice_name(choice)
    print("Your choice:", user_choice_name)

    # Computer choice
    comp_choice = random.randint(1, 3)
    comp_choice_name = get_choice_name(comp_choice)
    print("Computer chooses:", comp_choice_name)

    # Winner logic
    winner = decide_winner(choice, comp_choice)

    print(f"\nResult: {user_choice_name} vs {comp_choice_name}")
    
    if winner == "DRAW":
        print("🎯 It's a DRAW!")
    elif winner == "USER":
        print("🎉 You WIN!")
    else:
        print("💻 Computer WINS!")

    # Play again?
    again = input("\nPlay again? (Y/N): ").lower()
    if again == 'n':
        break

print("\nThanks for playing! 👋")
