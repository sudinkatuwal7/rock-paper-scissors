import random
chosen = int(input("What do you choose. Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))
print("\nYou chose:\n\n")
rock = ''''''
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
if chosen == 0:
    print(rock)
if chosen == 1:
    print(paper)
if chosen == 2:
    print(scissors)

print("\n\nComputer chose:\n\n")


comp_choice = random.choice(["Rock", "Paper", "Scissors"])
if comp_choice == "Rock":
    print(rock)
if comp_choice == "Paper":
    print(paper)
if comp_choice == "Scissors":
    print(scissors)

if chosen == 0:
    if comp_choice == "Scissors":
        print("You win!")
    elif comp_choice == "Rock":
        print("Draw")
    else:
        print("You lose!")

if chosen == 1 :
    if comp_choice == "Rock":
        print("You win!")
    elif comp_choice == "Paper":
        print("Draw!")
    else:
        print("You lose!")

if chosen == 2:
    if comp_choice == "Paper":
        print("You win!")
    elif comp_choice == "Scissors":
        print("Draw!")
    else:
        print("You lose!")




