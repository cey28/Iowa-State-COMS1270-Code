import random
# rockPaperScissors.py
# Ceylin Telli
# Date: July 27, 2025
# Lab #9 - Implements a simple Rock, Paper, Scissors game


def generateComputerMove():
    return random.choice(["Rock", "Paper", "Scissors"])


def determineWinner(playerMove, computerMove):
    if playerMove == computerMove:
        return "Draw"
    if (
        (playerMove == "Rock" and computerMove == "Scissors") or
        (playerMove == "Paper" and computerMove == "Rock") or
        (playerMove == "Scissors" and computerMove == "Paper")
    ):
        return playerMove
    else:
        return computerMove


def playRound(playerMove):
    computerMove = generateComputerMove()
    result = determineWinner(playerMove, computerMove)
    if result == "Draw":
        return "It's a Draw!"
    elif result == playerMove:
        return "Player Wins!"
    else:
        return "Computer Wins!"


if __name__ == "__main__":
    print("Welcome to Rock, Paper, Scissors!")
    rounds = int(input("Enter an odd number of rounds to play: "))
    while rounds % 2 == 0:
        print("Must be an odd number!")
        rounds = int(input("Enter an odd number of rounds to play: "))

    playerWins = 0
    computerWins = 0

    while playerWins <= rounds // 2 and computerWins <= rounds // 2:
        move = input("Choose Rock, Paper, or Scissors: ")
        result = playRound(move)
        print("Result:", result)

        if "Player" in result:
            playerWins += 1
        elif "Computer" in result:
            computerWins += 1

        if playerWins > rounds // 2:
            print("Player wins the game!")
            break
        elif computerWins > rounds // 2:
            print("Computer wins the game!")
            break
