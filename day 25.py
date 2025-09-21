print("Character Stats Generator")
print()
import random
def roll_dice():

  

  sides = int(input("How many sides on the dice?: "))
  roll = random.randint(1,sides)
  print()
  print("You rolled a", roll)
  

roll_dice()

def roll_dice_again():
  
  sides = 6
  roll = random.randint(1,sides)
  answer1 = roll
  sides2 = 8
  roll2 = random.randint(1,sides2)
  answer2 = roll2
  
  print()
  character1 = input("What is your characters name?: ")
  print()
  strength = answer1 * answer2
  print(f"The Strength for {character1} is {strength}")
  print()
  goAgain = input("Would you like to create another character? (yes/no): ")
  if goAgain == "yes":
    return roll_dice_again()
  else:
    print()
    print("Thank you for using the Character Stats Generator!")
    return character1, strength

roll_dice_again()
  

