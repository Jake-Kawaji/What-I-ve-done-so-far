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
    else:
        print("You lose as paper beats rock!")
elif user_action == "p":
    if computer_action == "r":
        print("You lose as paper beats rock!")
    else:
        print("You lose as scissors beats paper!")
elif user_action == "s":
    if computer_action == "p":
        print("You win as scissors beats paper!")
    else:
        print("You lose as rock beats scissors!")
else: print("Invalid Choice. Automatic lose!")
