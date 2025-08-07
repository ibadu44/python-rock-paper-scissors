"""WORKFLOW OF PROJECT:
1- Input from user(Rock, paper, scissor)
2- Computer choice (Computer will choose randomly not conditionally)
3- Result print

Cases:
A- Rock
Rock - Rock = tie
Rock - Paper = Paper win
Rock - scissor = Rock win

B- Paper
Paper - Paper = tie
Paper - Rock = Paper win
Paper - Scissor = Scissor win

C- Scissor
Scissor - Scissor = tie
Scissor - Rock = Rock win
Scissor - Paper = Scissor win

"""

import random
a='Rock'
b='Paper'
c='Sicssor'
item_list = [a, b, c]

user_choice = input("Enter your move = Rock, Paper, Scissor Press A for Rock , B for Paper , C for Scissor = ")
user_choice=user_choice.lower()
comp_choice = random.choice(item_list)
if user_choice =='a':
    user_choice=a
if user_choice =='b':
    user_choice=b
if user_choice == 'c':
    user_choice=c
print(f"User choice = {user_choice}, Computer choice = {comp_choice}")

if user_choice == comp_choice:
    print("Both chooses same: = Match Tie")

elif user_choice == a: #user choice Rock
    if comp_choice == b: # computer choise paper
        print("Paper covers Rock = Computer Win")
    else:
        print("Rock smashes Scissor = You win")

elif user_choice == b: #user choice paper
    if comp_choice == c: #Computer choice Scissor
        print("Scissor cuts paper, Computer Win")
    else:
        print("Paper covers rock, You win")

elif user_choice == c: #user choice Scissor
    if comp_choice == a: #computer choice Rock
        print("Scissor cuts paper, You win")
    else:
        print("Rock smashes scissor, Computer win")
