import random
import os



print("Let me think of Number Between 1 to 100 : ")
random_number = random.randint(1,100)

 



def number_guessing_game():
    difficulty_level = input("Choose level of difficulty....Type 'easy' or 'hard' : ").lower()
    if difficulty_level == 'easy':
     guess = 10
     print("😊 Great choice! You selected Easy Mode.\n You have 10 attempts to guess the correct number. Good luck! 🍀\n")
    elif difficulty_level == 'hard':
     guess = 5
     print("🔥 Brave choice! You selected Hard Mode.\n You have only 5 attempts to guess the correct number. Make every guess count! 🎯\n")
    else:
     print("Please enter a valid input")

    choose_guess = guess

    while guess != 0:
       user_guess = int(input("Make a guess : "))
       if user_guess != random_number:
        guess -= 1
        if user_guess < random_number:
         print("Too Low.....")
        elif user_guess > random_number:
         print("Too High....")
        print(f"You have {guess} attempts remaining to guess the number.")
       else:
        print(f"Congratulations ! You guess a correct number in {choose_guess - guess} attempts.")
        break

number_guessing_game()   

while True:
    play_again = input("Do you want to play again (yes/no) : ").lower()
    if play_again == 'yes':
       os.system('cls')
       print("----Welcome Again To Number Guessing Game :---- ")
       number_guessing_game() 
    else:
       print("See you next time! Stay safe and keep smiling. 😊💖")
       break