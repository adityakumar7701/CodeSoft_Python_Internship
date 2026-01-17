# Password Generator Application

import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password

while True:
    print("\n--- PASSWORD GENERATOR ---")
    try:
        length = int(input("Enter password length: "))

        if length <= 0:
            print("Length must be greater than 0.")
            continue

        password = generate_password(length)
        print("Generated Password:", password)

    except:
        print("Invalid input! Please enter a number.")

    choice = input("Generate another password? (y/n): ")
    if choice.lower() != "y":
        print("Password Generator closed.")
        break