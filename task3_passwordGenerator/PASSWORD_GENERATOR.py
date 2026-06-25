import random
import string
flag = True
while flag:
    length = int(input("Enter the desired password length: "))
    include_lowercase = input("Include lowercase letters? ( y / n ) : ").lower() 
    include_uppercase = input("Include uppercase letters? ( y / n ) : ").lower() 
    include_digits = input("Include digits? ( y / n )            : ").lower()
    include_special = input("Include special characters? ( y / n ): ").lower() 

    
    char_pool = ''
    if include_lowercase=='y':
        char_pool += string.ascii_lowercase
    if include_uppercase=='y':
        char_pool += string.ascii_uppercase
    if include_digits=='y':
        char_pool += string.digits
    if include_special=='y':
        char_pool += string.punctuation

    if not char_pool:
        print("No character types selected. Please select at least one type.")
        continue

    password = ''.join(random.choice(char_pool) for _ in range(length))
    print(f"Generated password: {password}")

    choice = input("Do you want to generate another password? (y/n): ").lower()
    if choice != 'y':
        flag = False
        print("Exiting the password generator. Goodbye!")

