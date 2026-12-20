import random
attempts = None
i = None
print("Welcome to the number Guessing Game!! ")
print("Guess a number between 1 and 100 ")
choice = 1
while True:
  attempts=0
  i=random.randint(1,100)
  if choice != 1:
    break
  while True:
      guess=int(input("Enter your guess: "))
      attempts +=1
      if guess == i:
          print("Congratulations! You guessed it correctly.")
          print("Total attempts: ",attempts)
          break
      elif guess < i:
          print("Too low! Try a bigger number. ")
      else:
          print("Too high! Try a smaller number. ")
  choice=int(input("do you want to play again (Yes-1/No-0) : "))
  
