import random
c = ["rock", "paper", "scissors"]
while (True):
    print("enter rock, paper or scissors")
    user = input().lower()
    print("user's choice:", user)
    computer = random.choice(c)
    print("computer's choice:", computer)
    if user == computer:
        print("play again")
    elif (user == "rock" and computer == "scissors"):
        print("user win the game")
        break
    elif (user == "paper" and computer == "rock"):
        print("user win the game")
        break
    elif (user == "scissors" and computer == "paper"):
        print("user win the game")
        break
    else:
        print("computer wins the game")
        break
