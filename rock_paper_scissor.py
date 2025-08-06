#Simple ROCK.PAPER,SCISSORS GAME USING PYTHON
import random

rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

paper = """
     _______
---'    ____)____
           ______)
           _______)
          _______)
---.__________)
"""

scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

game_pictures = [rock, paper, scissors]
your_choice = int(
    input("Enter your choice: 0 for Rock, 1 for Paper, 2 for Scissors: "))
# you can keep 0,1,2 or directly Rock,Paper,Scissors (your choice)
if (your_choice >= 3 or your_choice < 0):
  print("You entered an invalid number, you lose!")
else:
  print("You chose:")
  print(game_pictures[your_choice])

  computer_choice = random.randint(0, 2)
  print("Computer chose:")
  print(game_pictures[computer_choice])

  if (your_choice == computer_choice):
    print("It's a Draw")
  elif (your_choice == 0 and computer_choice == 2):
    print("You Win")
  elif (your_choice == 2 and computer_choice == 0):
    print("You Lose/computer wins")
  elif (computer_choice > your_choice):
    print("You Lose/computer wins")
  elif (your_choice > computer_choice):
    print("You Win")
