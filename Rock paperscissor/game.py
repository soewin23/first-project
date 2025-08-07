# ask the user to make a choice
# if the choice is not valid
# #print an error 
# let the computer to make a choice
# print choice
# Determint the winner
# Ask the user if they want to continue
# if not break




import random


ROCK = 'r'
PAPER = 'p'
SCISSORS = 's'


emojis = {ROCK : "🪨",PAPER :"📜", SCISSORS:"✂️"}
choices= tuple(emojis.keys())
print("-------------------------Rock-Paper-Scissors-----------------------")

def get_player_choice():
    while True:
        player_choice = input("rock, paper, scissors  (r/p/s) ").lower()
        print('--------')
        if player_choice  in choices:
            return player_choice
        else:
            print("Invalid Choice!. ")

def display_choice(player_choice, computer_choices):
        print(f'YOu choose {emojis[player_choice]}')
        print(f"Computer choose {emojis[computer_choices]}")
        print("-----------------")


def determinr_winner(player_choice, computer_choices):
    if player_choice == computer_choices:
        print("this is a tie!!")
        print("-------------")
    elif (
        (player_choice== ROCK and computer_choices == SCISSORS) or
        (player_choice== PAPER and computer_choices == ROCK) or
        (player_choice== SCISSORS and computer_choices == PAPER)):
        print("You win !!")# \ <-- for multiline statement

    else:
        print("Cmoputer wins!!")

def Play_game():


    while True:
        player_choice = get_player_choice()

        computer_choices = random.choice(choices)
        
        display_choice(player_choice, computer_choices)

        determinr_winner(player_choice, computer_choices)

        should_continue= input("Want to continue(y/n) : ").lower()
        print("-------------")
        if should_continue != 'y':
            break
    print("Thanks for playing!!")


Play_game()




