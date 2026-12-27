import os
print("--------------WELCOME TO SILENT AUCTION PROGRAM-----------------")
bidders_data = dict()
max = 0


while True:
    user_name = input("May your name please ! : ")
    bid = int(input("Your bid : "))
    bidders_data[user_name] = bid
    if bid > max:
        max = bid
        name = user_name
    any_bidder = input("There is any bidder (yes/no) : ")
    if any_bidder == 'yes':
         os.system("cls")
    else:
        print(f"{name} is winner with bid of {max}")
        break


        
  
print("All Bidders Are :")
print(bidders_data)