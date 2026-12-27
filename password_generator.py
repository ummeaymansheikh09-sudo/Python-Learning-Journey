import random
print("Welcome To The Password Generator : ")

small_alpha = "abcdefghijklmnopqrstuvwxyz"
capital_alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
alpha = small_alpha + capital_alpha

numbers = "0123456789"

symbols = "!@$%^&*()_?}{][|"

letter = int(input("How Many Letters Would You Like In Your Password :"))
symbol = int(input("How Many Symbols Would You Like :"))
number = int(input("How Many numbers Would You Like :"))

random_letters = random.sample(alpha,letter)
string_random_letters = ''.join(random_letters)

random_numbers = random.sample(numbers,number)
string_random_numbers = ''.join(random_numbers)

random_symbols = random.sample(symbols,symbol)
string_random_symbols = ''.join(random_symbols)

password = string_random_letters + string_random_numbers + string_random_symbols

password_list = list(password)
random.shuffle(password_list)
generated_password = ''.join(password_list)

print(f"Your Password : {generated_password}")