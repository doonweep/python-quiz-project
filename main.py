
score = 0

def welcome():
  print("Welcome to Quenton's Quizzes!")
  name = input("Please enter your name: ")

welcome()

def quiz(score, name):
  answer1 = input("What is the capital of France?: ")
  if answer1 == "Paris":
    print("You got it right!")
    score = score + 1
  else: print("You got it wrong!")

  print("Your score is now", score)

  answer2 = input("What is the largest country in the world?: ")
  if answer2 == "Russia":
    print("You got it right!")
    score = score + 1
  else: print("You got it wrong!")

  print("Your score is now", score)

  answer3 = input("Which country has the largest human population?: ")
  if answer3 == "India":
    print("You got it right!")
    score = score + 1
  else: print("You got it wrong!")

  print("Your score is now", score)

  answer4 = input("Which country is the smallest by land size?: ")
  if answer4 == "Vatican City":
    print("You got it right!")
    score = score + 1
  else: print("You got it wrong!")

  print("Your score is now", score)

quiz(score)

def finale(score):
  if score == 3:
    print("You acheived a score of 3. You have aced the quiz!")
  elif score == 2:
    print("You acheived a score of 2. You have exceptionally well!")

  elif score == 1:
    print("You acheived a score of 1. You could done better!")

  elif score == 2:
    print("You acheived a score of 0. Try again to reach a better score!")

finale(score)
