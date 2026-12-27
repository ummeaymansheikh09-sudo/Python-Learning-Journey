import random
import os
balance = 0
person = -1
class Bank:
    Bank_details = list()

    def Acccount_Creation(self,name,adharcard_no,phone_no,age,father_name,mother_name,accounttype = "separate"):
        __adharcard_no = adharcard_no
        __phone_no = phone_no
        __account_number = random.choices(range(10),k=14)
        __account_number = ''.join(map(str,__account_number))

        if age < 18:
            print("You are under 18 years so you cant open separate account.")
            user_choice =input("Do you want to open the account with your mother or your father?")
            print(f"{name} Your account successfully created with your {user_choice}")
            accounttype = "Joint Account"
        else:
            print(f"\n{name} your bank account created successfully.")

        global balance
        self.Bank_details.append({
            "Name" : name ,
            "phoneNo" :__phone_no,
            "Mother Name" :mother_name,
            "Father Name" :father_name,
            "AdharCard" :__adharcard_no,
            "AccountNo" : __account_number,
            "Age" : age,
            "AccountType" : accounttype,
            "Balance" : balance
            }
            )
        

    def Deposite(self ,amount):
        self.amount = amount
        global balance
        global person
        self.Bank_details[person]["Balance"] = balance + amount
        balance = self.Bank_details[person]["Balance"]
        print(f"Now your bank balance : {self.Bank_details[person]["Balance"]}")
      

    def Withdraw(self , amount):
        if amount <= self.Bank_details[person]["Balance"]:
            self.Bank_details[person]["Balance"] -= amount
            print(f"Now your bank balance : {self.Bank_details[person]["Balance"]}")
            global balance
            balance = self.Bank_details[person]["Balance"]
        else:
            print("Insufficient Balance\nSorry! we cant withdraw")

    def display_bank_details(self):
        print("\n")
        i = 0
        while i != len(self.Bank_details):
            for key in self.Bank_details[i]:
             print(f"{key} : {self.Bank_details[i][key]}")
            print("\n")
            i += 1
            
          
       

print("----------WELCOME TO RESERVE BANK OF INDIA----------\n")
Continue = True
while Continue:
 
 user_enter = int(input("\n1. To Create Account\n2. To Deposite Money\n3. To Withdraw Money\n4. To Show Bank Deatils\n5. Exit\nEnter : "))
 b = Bank()

 if user_enter == 1:
    os.system('cls')
    balance = 0
    person += 1
    user_name = input("Please! Enter Your Name : ").title()
    user_phoneNO = input("Please! Enter PhoneNo Here: ")
    user_adharcard = input("Please! Enter Adhar Card No : ")
    user_age = int(input("How Old Are You :")) 
    father_name = input("Enter your father name : ").title()
    mother_name = input("Enter your mother name : ").title() 
    b.Acccount_Creation(name=user_name,adharcard_no=user_adharcard,phone_no=user_phoneNO,age=user_age,father_name=father_name,mother_name=mother_name)

 elif user_enter == 2:
     deposite_amount = int(input("Enter amount which you have to deposite : "))
     b.Deposite(deposite_amount)

 elif user_enter == 3:
     withdraw_amount = int(input("Enter amount :"))
     b.Withdraw(withdraw_amount)

 elif user_enter == 4:
     b.display_bank_details()

 elif user_enter == 5:
      print("Bye,Have a nice day...")
      Continue = False
 else:
     print("\nEnter Valid choice.")