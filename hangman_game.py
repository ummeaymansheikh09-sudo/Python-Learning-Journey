import random
stages = [
"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|   |
 /    |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
"""
]
general_list = ["apple", "banana", "orange", "mango", "grapes",
    "watermelon", "pineapple", "strawberry", "papaya", "kiwi",
    "lotus", "rose", "sunflower", "hibiscus", "marigold",
    "jasmine", "lily", "orchid", "tulip", "daisy",
    "elephant", "tiger", "lion", "giraffe", "zebra",
    "kangaroo", "dolphin", "penguin", "rabbit", "monkey",
    "computer", "keyboard", "monitor", "internet", "python",
    "programming", "developer", "algorithm", "database", "software",
    "school", "college", "teacher", "student", "library",
    "pencil", "notebook", "backpack", "calculator", "science",
    "planet", "galaxy", "rocket", "satellite", "astronaut",
    "mountain", "river", "ocean", "desert", "rainbow"]

random_word = random.choice(general_list)

empty_list = [" _"]*len(random_word)
guess = 6

print("----------WELCOME TO HANGMAN GAME!---------")
print(empty_list)
count = 0
while guess != 0 and " _"  in empty_list:
   
    
    user_input = input("Guess The Word in 6 Guesses ,Good Luck :")
    found = 0

    for letter in range(len(random_word)):
     
     if user_input == random_word[letter]:
       empty_list[letter] = user_input
       print(stages[count]) 
       found = 1
      
    if not found:
       count += 1 
       print(stages[count]) 
       
       guess -= 1 
       print(f"😅 Not this time! You have {guess} guesses left.\n")
       
      

    print(empty_list) 

if guess == 0:
   print("\n😔 Oops! No more guesses left, Better luck next time!")
   print("Correct word Was :",random_word)
if guess != 0 and " _" not in empty_list:
   print("🎊Excellent work! You cracked the word.🎊")