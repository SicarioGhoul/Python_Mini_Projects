import random
logo = r"""
  / _ \_   _  ___  ___ ___  /__   \ |__   ___    /\ \ \_   _ _ __ ___ | |__   ___ _ __ 
 / /_\/ | | |/ _ \/ __/ __|   / /\/ '_ \ / _ \  /  \/ / | | | '_ ` _ \| '_ \ / _ \ '__|
/ /_\\| |_| |  __/\__ \__ \  / /  | | | |  __/ / /\  /| |_| | | | | | | |_) |  __/ |   
\____/ \__,_|\___||___/___/  \/   |_| |_|\___| \_\ \/  \__,_|_| |_| |_|_.__/ \___|_| 
"""
print(logo)
won = False
print("Welcome to Number Guessing Project!")
print("I'm thinking of a number between 1 and 100.")
Number = int(random.randint(1, 100))
Difficulty = input("Choose a difficulty. Type easy or hard: ")
if Difficulty == "easy":
    attempts = 10
elif Difficulty == "hard":
    attempts = 5
while attempts > 0:
    print(f"You have {attempts} attempts remaining to guess the number.")
    Guess = int(input("Make a guess: "))
    if Guess > Number:
        print("Too high.")
        print("Guess again.")
    elif Guess < Number:
        print("Too low.")
        print("Guess again.")
    else:
        print(f"You got it! The number was {Guess}")
        won = True
        break
    attempts -= 1

if not won:
    print("You have run out of guesses.Refresh to run again")