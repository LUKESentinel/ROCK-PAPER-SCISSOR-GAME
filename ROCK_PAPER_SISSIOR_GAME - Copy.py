
import random

choices = ["rock", "paper", "scissor"]


user_score = 0
computer_score = 0

while True:
    computer = random.choice(choices)

    user = input("Enter:  rock,  paper,  scissor =").lower().strip()

    if user not in choices:
       print("Invalid input!")
       continue

    if computer == user:
        print("DRAW!")

    elif computer == "rock" and user == "paper":
        print("YOU WIN!🥳🥳")
        user_score +=  1

    elif computer == "paper" and user == "scissor":
        print("YOU WIN!🥳🥳")  
        user_score += 1     

    elif computer == "scissor" and user == "rock":
        print("YOU WIN!🥳🥳")  
        user_score += 1

    else:
       print("YOU LOSE!")
       computer_score = computer_score + 1

    print("computer chose:", computer)


    print("computer score:", computer_score)
    print("your score:", user_score)
    
    again = input("do you want to try again?: y/n =" ).lower()        
    if again == "n":  
      break



































































