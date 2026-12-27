import random
AI = random.randint(0,2)
user_input = int(input("Rock:0 Paper:1 Scissor:2 ->"))
print(f"You: {user_input} \n AI: {AI}")
if AI == user_input:
    print("No One Won 😔")
elif AI == 2 and user_input == 0:
    print("You Won 😉")
elif AI == 0 and user_input == 2:
    print("AI Won 😜")
elif AI > user_input:
    print("AI Won 😜")
else:
    print("You Won 😉")