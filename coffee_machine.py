import coffee_machine_database   
total_money = 0
def user_money():
    taking_5_rupees = int(input("How many ₹5 coins you have :"))
    taking_10_rupees = int(input("How many ₹10 coins you have :"))
    taking_20_rupees = int(input("How many ₹20 coins you have :"))
    taking_50_rupees = int(input("How many ₹50 coins you have :"))
    taking_100_rupees = int(input("How many ₹100 coins you have :"))
    user_money = (5 * taking_5_rupees) + (10 * taking_10_rupees) + (20 * taking_20_rupees) + (50 * taking_50_rupees) + (100 * taking_100_rupees)
    return user_money

def enough_money_or_not(list_name,user_total_money):
    coffee = getattr(coffee_machine_database , list_name)
    if user_total_money > coffee["price"]:
        return_money = user_total_money - coffee["price"]
        global total_money
        total_money +=  coffee["price"]
        print(f"Take your change  ₹{return_money}.")
        print("Your Order is ready . Have a nice day !")
    elif user_total_money < coffee["price"]:
        print("Sorry we cant make it , money is not enough.")
    else:
        total_money +=  coffee["price"]
        print("Your order is ready . Have a nice day !")


while True:
    print("Espresso : ₹120\nLatte : ₹180\nCappuccino : ₹200")
    print("If you want to see report enter 'report' or to see total sales enter 'total sales' \n")

    user_input = input("Which Coffee do you want to drink : ").lower()



    if user_input == 'espresso':
     if coffee_machine_database.available["coffee"] >= 18 and  coffee_machine_database.available["water"] >= 30:
        coffee_machine_database.available["coffee"] -= 18
        coffee_machine_database.available["water"] -= 30
        user_total_money = user_money()
        enough_money_or_not(list_name = "espresso" , user_total_money = user_total_money )
     else:
        print("Sorry Espresso ingredients are not available we cant make it.")
    
    elif user_input == 'latte':
     if coffee_machine_database.available["espresso"] >= 30 and  coffee_machine_database.available["steamed milk"] >= 180 and coffee_machine_database.available["milk foam"] >= 20:
        coffee_machine_database.available["espresso"] -= 30
        coffee_machine_database.available["steamed milk"] -= 180
        coffee_machine_database.available["milk foam"] -= 20
        user_total_money = user_money()
        enough_money_or_not(list_name = "latte" , user_total_money = user_total_money )
     else:
         print("Sorry latte ingredients are not available we cant make it.")
         


    elif user_input == 'cappuccino':
     if coffee_machine_database.available["espresso"] >= 30 and  coffee_machine_database.available["steamed milk"] >= 60 and coffee_machine_database.available["milk foam"] >= 60:
        coffee_machine_database.available["espresso"] -= 30
        coffee_machine_database.available["steamed milk"] -= 60
        coffee_machine_database.available["milk foam"] -= 60
        user_total_money = user_money()
        enough_money_or_not(list_name = "cappuccino" , user_total_money = user_total_money )
     else:
         print("Sorry cappuccino ingredients are not available we cant make it.")
         

    elif user_input == 'report':
     print("\nLeft Ingredients Are : ")
     for key,value in coffee_machine_database.available.items():
        if key == "coffee":
             print(f"{key} : {value}g.")
        else:
             print(f"{key} : {value}ml.")

    elif user_input == 'total sales':
       print(f"Total sales : {total_money} ")
       
    
    else:
     print("Sorry ! we can not understand what you want to say.")

    user_choice = input("\nDo you want one more coffee? (yes/off) : ").lower()
    if user_choice == 'yes':
     print("okay !")

    elif user_choice == 'off':
     print("Coffee machine is now turned off. Thank you!")
     print("See you next time! Stay safe and keep smiling. 😊💖")
     break