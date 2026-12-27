import os

def calculator(num1,num2,operation):
    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    elif operation == '/':
        result = num1 / num2
    return result
   
num1 = int(input("Enter the first number : "))
operation = input("pick one operation ( + , - , * , / ) : ")
num2 = int(input("Enter the second number : "))

calculated_result = calculator(num1=num1,num2=num2,operation=operation)
print(f"Result : {calculated_result}")

while True:
    user_choice = input(f"Enter 'yes' to continue calculation with {calculated_result} or 'no' to start new calculation or 'x' to exit : ").lower()

    if user_choice == 'yes':
        operation = input("pick one operation ( + , - , * , / ) : ")
        num2 = int(input("Enter the second number : "))
        calculated_result = calculator(num1=calculated_result,num2=num2,operation=operation)
        print(f"Result : {calculated_result}")

    elif user_choice == 'no':
        os.system('cls')
        num1 = int(input("Enter the first number : "))
        operation = input("pick one operation ( + , - , * , / ) : ")
        num2 = int(input("Enter the second number : "))
        calculated_result = calculator(num1=num1,num2=num2,operation=operation)
        print(f"Result : {calculated_result}")

    elif user_choice == 'x':
        print("See you next time! Stay safe and keep smiling. 😊💖")
        break

    else:
        print("Oops! 😅 I couldn't understand your response.\nPlease enter only 'yes' or 'no' or 'x' .\nSince I couldn't recognize your input, I'll end the program for now.\nGoodbye, and have a wonderful day! 👋✨")
        break