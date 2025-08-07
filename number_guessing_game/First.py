# Generate a random number
# \#loop 
# Ask the user to make a guess
#If not a valid number
#   print an error
# if number < guess
    #print is too low 
# if number> guess
    #printtoo high
# Else 
    #  print well done

import random

number_to_guess = random.randint(1,100)
while True:
    try:
        guess = int(input("Guess the number between 1 and 100 : "))
        if guess < number_to_guess:
            print("Number is too low, try again!")
        elif guess > number_to_guess:
            print("number is too high, try again!")
        else:
            print("Comgratulations!!, you guess the correct number ")
            break

    except ValueError:
        print("Enter a valid number")






