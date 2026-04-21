import random

print("Welcome to Number Guessing Game!")
print("Rules:")
print("1. You have to guess a number between 1 and 7. ")
print("2. You have only 3 attempts. ")

lowNum = 1
highNum = 7
randomNum = random.randint(lowNum, highNum)
userNum = 0
userAttempts = 3


def userAttemptsHandling(userNum,randomNum):
    if userNum == randomNum:
     print("Congratulations! You guessed the number correctly.")
     exit
    else:
     print("Sorry! You guessed the number incorrectly.")
     print("Try again.")
  




while(userAttempts != 0):
    print(f"Guess a number between {lowNum} and {highNum}.")
    userNum = int(input("Enter your guess: "))
    userAttemptsHandling(userNum, randomNum)
    userAttempts  -= 1
    print(f"You have {userAttempts} attempts left.")
print("sorry! You should try next time")
