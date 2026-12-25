# Five pupils can play the game at once.
# Each player chooses a number between 1 and 100. Then a random number is generated.
# Whoever was furthest from the random number is out of the game.
# The four remaining players then pick a new number.
# This continues with one player being removed each round until only one player is left and they are the winner.
#Add your own flair and additional features to your program as an extension,
# including preventing the same number being chosen by multiple players
import random
import time

print("A random number will be generated between 1 and 100 in 10 seconds, GET READY: ")

for i in range(10, 0, -1):
    print(i)
    time.sleep(1)

print("Here the 5 are!!!!")

random_number_list = []

for i in range(5):
    random_number = random.randint(1, 100)
    random_number_list.append(random_number)
    print(random_number, end=" ")

time.sleep(8)
print("\n" * 200)

guessed_numbers = input("Enter all the numbers that you remember: ").replace(","," ").split()
name_list = []

if guessed_numbers == [str(num) for num in random_number_list]:
    print("Correct! You remembered all the numbers")
else:
    print("The correct order was:", *random_number_list)

print("Welcome to my guessing game where 5 players will input a number and the closest to the random number will win!!! ")
name_list = []
guessed_list = []
random_number = random.randint(1,100)
for i in range(5):
    name = input("Enter your name(quit to end): ").title().strip().replace(","," ")
    if name.lower() == "quit":
        reason = input("Why do u not want to play my interesting game??? - Do you want to play(Y/N): ").strip().lower()
        if reason == "y":
            print("You have come to your senses")
            continue
        else:
            print("You're boring!!!")
        # break will only exit the loop but still run the countdown of the game and not the entire program - so we use "raise SystemExit" to completely end the program.
        raise SystemExit
    else:
        name_list.append(name)
        print(f"Welcome {name}, Get Ready For My Game, - in 10 secs!!! ")
print("Loading...")
print("\u27F3")
for j in range(10,0,-1):
    print(j)
    time.sleep(1)
print("\n" * 60)
print("The available players are " + str(name_list))
print(f"{name_list[0]} starts:  ")

def guess():
    while True:
     try:
        guessed_number = int(input("Enter any number between 1 and 100 please: "))
        if guessed_number < 1 or guessed_number > 100:
            print("Please enter a number between 1 and 100 you monkey!!!!")
        elif guessed_number in guessed_list:
            print(f"{guessed_number} has already been guessed!!! Please try again")
            guessed_number = int(input("Enter any number between 1 and 100 please: "))
     except ValueError:
            print(f"{guessed_number} is not a number!!!")
     else:
            print("Thank you for your inputted answer")
            guessed_list.append(guessed_number)
     break
while True:
    for i in range(len(name_list)):
        print(f"{name_list[i]} starts:  ")
        i += 1
        for j in range(1):
              guess()


    break
print(f"The random number is {random_number}")
print(guessed_list)
closest = min(guessed_list, key=lambda x: abs(x - random_number))
print(f"{closest} wins")
for k in range(len(guessed_list)):
    if guessed_list[k] == closest:
        print(f"{name_list[k]} wins the game and the rest are losers!!!")
memory_testing = input("What was the original 5 numbers in the previous game:  ").replace(","," ").split()
if memory_testing == [str(num) for num in random_number_list]:
    print("Correct! You remembered all the numbers")
else:
    print(f"The correct order was: {random_number_list}")
print("I randomly asked you to enter the original 5 numbers to compare immediate memory retenton with delayed memory retention")