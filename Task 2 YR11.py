user_points = int('0')
computer_points = int('0')

games = int(input("How many games would you like to play? "))


for x in range (games):
    import random
    user_action = input("Enter a choice (r for rock, p for paper, s for scissors): ")
    possible_actions = ["r", "p", "s"]
    computer_action = random.choice(possible_actions)
    print(f"\nYou chose {user_action}, computer chose {computer_action}.\n")
    if user_action == computer_action:
        print(f"It's a draw as both players selected {user_action}")
    elif user_action == "r":
        if computer_action == "s":
            print("You win as rock beats scissors!")
            user_points = (user_points +1)
        else:
            print("You lose as paper beats rock!")
            computer_points = (computer_points + 1)
    elif user_action == "p":
        if computer_action == "r":
            print("You win as paper beats rock!")
            user_points = (user_points +1)
        else:
            print("You lose as scissors beats paper!")
            computer_points = (computer_points + 1)
    elif user_action == "s":
        if computer_action == "p":
            print("You win as scissors beats paper!")
            user_points = (user_points +1)
        else:
            print("You lose as rock beats scissors!")
            computer_points = (computer_points + 1)
else: print("Invalid Choice. Automatic lose!")
print (user_points)
print (computer_points)
if user_points == computer_points:
    print ("This round ends in a draw.")
elif user_points > computer_points:
    print ("You win this round.")
else:
    print ("You lose this round.")
