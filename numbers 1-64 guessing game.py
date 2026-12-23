import random
print("Welcome to Jake's amzing super coolrandom number game")
print("You will have to guess a number between 1 and 64")
print("I will tell you if the number is higher or lower")
print("You should get it in 6 guesses or less")
myNumber = random.randint(1,64)
guess = int(input("Now type your guess:  "))
numberOfGuesses = 1
while guess != myNumber:
    if guess > myNumber:
        print("Your guess is too high")
    else:
        print("Your guess is too low")

    guess = int(input("Guess again:  "))
    numberOfGuesses = numberOfGuesses + 1

print("Finally you got it correct!! It took you", numberOfGuesses, "guesses\n")
input("\nPress Enter to exit")
