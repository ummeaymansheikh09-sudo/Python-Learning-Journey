espresso = {
    "ingredients": ["coffee", "water"],
    "price": 120,
    "quantity": {
        "coffee": 18,
        "water": 30
    }
}

latte = {
    "ingredients": ["espresso", "steamed milk", "milk foam"],
    "price": 180,
    "quantity": {
        "espresso": 30,
        "steamed milk": 180,
        "milk foam": 20
    }
}

cappuccino = {
    "ingredients": ["espresso", "steamed milk", "milk foam"],
    "price": 200,
    "quantity": {
        "espresso": 30,
        "steamed milk": 60,
        "milk foam": 60
    }
}

available = {
    "milk": 500,
    "milk foam": 500,
    "coffee": 100,
    "water": 1000,
    "steamed milk": 500,
    "espresso": 200
}

total_money = 0


def user_money():
    taking_5_rupees = int(input("How many ₹5 coins you have: "))
    taking_10_rupees = int(input("How many ₹10 coins you have: "))
    taking_20_rupees = int(input("How many ₹20 coins you have: "))
    taking_50_rupees = int(input("How many ₹50 coins you have: "))
    taking_100_rupees = int(input("How many ₹100 coins you have: "))

    money = (
        5 * taking_5_rupees
        + 10 * taking_10_rupees
        + 20 * taking_20_rupees
        + 50 * taking_50_rupees
        + 100 * taking_100_rupees
    )

    return money


def enough_money_or_not(list_name, user_total_money):
    global total_money

    coffee = globals()[list_name]

    if user_total_money > coffee["price"]:
        return_money = user_total_money - coffee["price"]
        total_money += coffee["price"]

        print(f"Take your change ₹{return_money}.")
        print("Your order is ready. Have a nice day!")

    elif user_total_money < coffee["price"]:
        print("Sorry, we can't make it. Money is not enough.")

    else:
        total_money += coffee["price"]
        print("Your order is ready. Have a nice day!")


while True:
    print("\nEspresso: ₹120")
    print("Latte: ₹180")
    print("Cappuccino: ₹200")

    print("\nEnter 'report' to see ingredients.")
    print("Enter 'total sales' to see total sales.")

    user_input = input("\nWhich coffee do you want to drink: ").lower()

    if user_input in ["espresso", "latte", "cappuccino"]:

        coffee = globals()[user_input]

        if all(available[item] >= quantity
               for item, quantity in coffee["quantity"].items()):

            user_total_money = user_money()

            if user_total_money >= coffee["price"]:
                for item, quantity in coffee["quantity"].items():
                    available[item] -= quantity

            enough_money_or_not(user_input, user_total_money)

        else:
            print(f"Sorry! Ingredients for {user_input} are not available.")

    elif user_input == "report":
        print("\nLeft Ingredients Are:")

        for key, value in available.items():
            if key == "coffee":
                print(f"{key}: {value}g.")
            else:
                print(f"{key}: {value}ml.")

    elif user_input == "total sales":
        print(f"Total sales: ₹{total_money}")

    else:
        print("Sorry! We cannot understand what you want to say.")

    user_choice = input(
        "\nDo you want one more coffee? (yes/off): "
    ).lower()

    if user_choice == "yes":
        print("Okay!")

    elif user_choice == "off":
        print("Coffee machine is now turned off. Thank you!")
        print("See you next time! Stay safe and keep smiling.")
        break