import random


# Rock Paper Scissors Game
def intro():
    name = input("Enter your name: ")
    print(f"Hello, {name}! Welcome to Rock Paper Scissors.")
    return name


def play():
    choices = ["rock", "paper", "scissors"]
    while True:
        user = input("Choose 'rock', 'paper', or 'scissors': ").lower().strip()
        if user in choices:
            break
        print("Invalid choice. Please choose rock, paper, or scissors.")

    computer = random.choice(choices)
    print(f"You chose: {user}")
    print(f"Computer chose: {computer}")
    return user, computer


def determine_winner(user, computer):
    if user == computer:
        return "It's a tie!"
    if (
        (user == "rock" and computer == "scissors")
        or (user == "paper" and computer == "rock")
        or (user == "scissors" and computer == "paper")
    ):
        return "You win!"
    return "Computer wins!"


def main():
    name = intro()
    user_score = 0
    computer_score = 0

    while True:
        user, computer = play()
        result = determine_winner(user, computer)
        print(result)

        if result == "You win!":
            user_score += 1
        elif result == "Computer wins!":
            computer_score += 1

        print(f"Score - {name}: {user_score}, Computer: {computer_score}")

        play_again = input("Do you want to play again? (yes/no): ").lower().strip()
        if play_again != "yes":
            break


if __name__ == "__main__":
    main()
