alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

def encryption(encrypt,shift_key):
 encrypted_text = ""
 empty_list = list(encrypt)
 for letter in range(len(empty_list)):
  if empty_list[letter] in alphabet:
   encrypted_text_index = ( alphabet.index(empty_list[letter]) + shift_key ) % 26
   encrypted_text += alphabet[encrypted_text_index]
  else:
   encrypted_text += " "
 print(encrypted_text)
   
def decryption(decrypt,shift_key):
 decrypted_text = ""
 empty_list = list(decrypt)
 for letter in range(len(empty_list)):
  if empty_list[letter] in alphabet:
   decrypted_text_index =  alphabet.index(empty_list[letter]) - shift_key 
   if decrypted_text_index < 0:
    decrypted_text_index += 26
    decrypted_text += alphabet[decrypted_text_index]
   else:
    decrypted_text += alphabet[decrypted_text_index]
  else:
   decrypted_text += " "
 print(decrypted_text)

while True:
 user_input = input("Type 'encrypt' For Encryption , Type 'decrypt' For Decryption : ").lower()
 if user_input == 'encrypt':
  encrypt = input("Enter The Mesaage You Want To Encrypt : ")
  shift_key = int(input("Enter The Shift Key : "))
  encryption(encrypt=encrypt , shift_key=shift_key)
 elif user_input == 'decrypt':
  decrypt = input("Enter The Mesaage You Want To Decrypt : ")
  shift_key = int(input("Enter The Shift Key : "))
  decryption(decrypt=decrypt , shift_key=shift_key)
 else:
  print("Please ! Enter valid Input.")

 user_choice = input("Do You Again Want To Encrypt Or Decrypt To Text :(yes/exit) : ").lower()
 if user_choice == 'yes':
  print("Awesome! Let's go again. 🚀")
 elif user_input == 'exit':
  print("Thank you for using the Caesar Cipher Program. Have a great day! 😊")
  break
 else:
  print("Oops! 😅 I couldn't understand your response.\nPlease enter only 'yes' or 'no'. \nSince I couldn't recognize your input, I'll end the program for now.\nSee you next time! Stay safe and keep smiling. 😊💖")
  break