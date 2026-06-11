# this file should run a riddle guessing game

from helpers import *

# all_trivias = get_all_riddles()   
# all_trivias = get_random_riddles(5)

print("-----------------------------------")
print("----- Welcome to the Riddler -----")
print("-----------------------------------")
print()

difficulty = input("Select your difficulty (easy, medium, hard): ")
all_trivias = get_riddles_difficulty(difficulty, 5)

i = 1

for trivia in all_trivias:
    # print(f"--Trivia #{trivia['id']}")
    print(f"Riddle {i} : {trivia['question']}")

    # print(trivia['question'])
    increment_riddle_column("total_guesses", trivia['id'])

    guess = input("Guess: ")
    if guess == trivia['answer']:
        print("Correct :) \n")
        increment_riddle_column("correct_guesses", trivia['id'])
    else:
        print("Incorrect :(")
        print(f"The correct answer is: {trivia['answer']} \n")
    update_difficulty(trivia)
    i+=1

