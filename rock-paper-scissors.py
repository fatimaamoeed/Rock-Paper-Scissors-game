import random

choices = ["rock","paper","scissors"]

while True:
    player = input("enter your choice or q to end:").lower()
    if player == "q":
        print("thanks for playing")
        break

    while player not in choices:
        player = input("invalid choice choose again:").lower()


    computer = random.choice(choices)
    print("computer choose:",computer)

    if computer == player:
        print("tie")
    elif (
        (player == "rock" and computer == "scissors") or
        (player == "paper" and computer == "rock") or
        (player == "scissors" and computer == "paper")
    ):
        print("you win")
    else:
        print("you lose")







