from random import random
import random
import string

passwords = {}

# Load existing password file
try:
    with open("passwords.txt", "r") as file:
        for line in file:
            website, pwd = line.strip().split(":")
            passwords[website] = pwd
except:
    pass

def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&*()_+"
    password = "".join(random.choice(chars) for _ in range(8))
    return password

while True:
    print("\n-----------Personal Password Manager-----------\n")
    print("1. Save password")
    print("2. View passwords")
    print("3. Generate password")
    print("4. Exit")
    
    choice = input("Enter your choice: ")
    if choice == "1":
        site = input("Enter website: ")
        pwd = input("Enter password: ")
        
        passwords[site] = pwd
        with open("passwords.txt", "a") as file:
            file.write(f"{site}:{pwd}\n")

        print("Password saved successfully!")
    elif choice == "2":
        if not passwords:
            print("No passwords saved yet.")
        else:
            for site, pwd in passwords.items():
                print(f"{site}: {pwd}")
    elif choice == "3":
        print("Generated password: ", generate_password())
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
            
    