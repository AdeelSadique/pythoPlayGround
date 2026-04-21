def calculateMilkCost():
    print("Welcome to the Milk Cost Calculator!")
    print("Enter the price of milk:")
    price = float(input())
    print("Enter the Quantity per month :")
    quantity = float(input())
    print("The total cost of milk is:" , price * quantity)

def calculateBreadCost():
    print("Welcome to the Bread Cost Calculator!")
    print("Enter the price of bread:")
    price = float(input())
    print("Enter the Quantity per month :")
    quantity = float(input())
    print("The total cost of bread is:" , price * quantity)

# calculateMilkCost()
userChoice = "yes"
while userChoice == "yes":
    print("Welcome to the Grocery Cost Calculator!")
    print("1. Milk")
    print("2. Bread")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        calculateMilkCost()
    else:
        calculateBreadCost()
    print("Do you want to continue? (yes/no)")
    userChoice = input()
    
