"""
main.py: druhý projekt do Engeto Online Python Akademie
author: Kristýna Růžičková
email: krist.ruzickova@gmail.com
"""

import random

#function to generate a number(4 unique digits, can't start with 0, no duplicites)
length = 4
def generate_number(length):
    while True:
        generated_number = random.sample("0123456789", length)
        if generated_number[0] != '0':
            return "".join(generated_number)

#function to evaluate guess
def evaluate_guess(generated_number, guess):
    bulls = 0
    cows = 0
    for cislice in range(length):
        if guess[cislice] == generated_number [cislice]:
            bulls += 1
        elif guess[cislice] != generated_number [cislice] and guess[cislice] in generated_number:
            cows += 1
    return bulls, cows

#print results, singular/plural form
def print_results(bulls, cows):
    bull_word = "bull" if bulls == 1 else "bulls"
    cow_word = "cow" if cows == 1 else "cows"
    print(f"{bulls} {bull_word}, {cows} {cow_word}")

#say hello and introduce the game
print("Hello!\n" + 50 * "-")
print("\nI've generated a random 4 digit number for you."
"\nLet's play a bulls and cows game.\n" + 50 * "-")
print("\nIf you want to end this round, write 'exit'.\n" + 50 * "-")

#round loop
def play_round(rounds, game_results):
    generated_number = generate_number(length)
    attempts = 1
    print(f"Round: {rounds}")

    #inner loop for guessing and giving results
    while True:
        guess = input("Enter a number: ")
        guess = str(guess)
        # exit ends the game
        if guess.lower() == "exit":
            print("End of the game. See you next time!\n" + 50 * "-")
            return False
        # warning if number doesn't contain 4 digits, contains duplicities, starts with 0, not digit
        if len(guess) != length or guess[0] == "0" or not guess.isdigit() or len(set(guess)) != length:
            print("Enter a valid number (4 digits, no duplicities, can't start with 0.")
            continue
        #show how many bulls/cows
        bulls, cows = evaluate_guess(generated_number, guess)
        print_results(bulls, cows)
        #save results
        game_results[rounds] = attempts
        attempts += 1
        #print results at the end of the round
        if bulls == length:
            print(f"Correct! You've guessed the right number in {attempts} attempts.\n" + 50 * "-")
            print("\nSummary:")
            print("Round|Attempts")
            print("-" * 14)
            for rounds, attempts in game_results.items():
                print(f"{str(rounds).center(5)}|{str(attempts).center(6)} | ")
            return True
        
#game loop, new round/end game
def run_game():
    rounds = 1
    game_results = {}
    while True:
        continue_game = play_round(rounds, game_results)
        if not continue_game:
            break
        while True:
            another_round = input("Would you like to start a new round? (yes/no): ").lower()
            if another_round in ["yes", "no"]:
                break
            print("Please answer 'yes' or 'no'.")
        if another_round == "no":
            print("Thanks for playing and see you next time!\n" + 50 * "-")
            break
        rounds +=1
run_game()





