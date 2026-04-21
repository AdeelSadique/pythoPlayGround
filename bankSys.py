print("Welcome to ATM Machine")


# yourwork here
userAccount = 0

userMode = "yes"
while(userMode != "no"):
 print("Select 1 to 4")
 print("Press 1 for Withdrawal")
 print("Press 2 for Deposit")
 print("Press 3 for Balance Check")
 print("Press 0 for exit")
 userChoice = int(input("Enter your choice: "))

 if userChoice == 1:
     print("Please select the amount to withdraw")
     userAmount = int(input())
     if userAmount > userAccount :
        print("Sorry! Insufficient Balance")
     else:
         print(f"You got: {userAmount}")
         userAccount -= userAmount
        
     
     userMode = input("Want to continue: yes/no")
    
 elif userChoice == 2:
     print("How Much amount you want to depsit")
     userDepositAmount = int(input())
     userAccount += userDepositAmount
     userMode = input("Want to continue: yes/no")
 elif userChoice == 3:
     print("Your current balance is: ", userAccount)
     
     
     userMode = input("Want to continue: yes/no")
 else:
     print("Thanks! for using ATM")
     exit
     

    

   




