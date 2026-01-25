
import re
import os

FILE_NAME = "users.txt"

# ---------- Username Validation ----------
def validate_username(username):
    pattern = r'^[A-Za-z][A-Za-z0-9._]*@[A-Za-z]+\.[A-Za-z.]+$'
    if re.match(pattern, username) and "@." not in username:
        return True
    return False


# ---------- Password Validation ----------
def validate_password(password):
    if len(password) < 6 or len(password) > 16:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"[0-9]", password):
        return False
    if not re.search(r"[!@#$%^&*()_+=\-]", password):
        return False
    return True


# ---------- Registration ----------
def register():
    print("\n--- REGISTRATION ---")
    while True:
        username = input("Enter username (email): ")
        if validate_username(username):
            break
        print(" Invalid username format")

    while True:
        password = input("Enter password: ")
        if validate_password(password):
            break
        print(" Weak password")

    with open(FILE_NAME, "a") as file:
        file.write(username + ":" + password + "\n")

    print(" Registration successful!\n")


# ---------- Login ----------
def login():
    print("\n--- LOGIN ---")
    username = input("Enter username: ")
    password = input("Enter password: ")

    if not os.path.exists(FILE_NAME):
        print(" No users found. Please register first.")
        return

    with open(FILE_NAME, "r") as file:
        users = file.readlines()

    for user in users:
        stored_username, stored_password = user.strip().split(":")
        if username == stored_username and password == stored_password:
            print(" Login successful!")
            return

    print(" Invalid credentials")
    choice = input("Forgot password? (yes/no): ").lower()
    if choice == "yes":
        forgot_password()
    else:
        print("Please try again.")


# ---------- Forgot Password ----------
def forgot_password():
    username = input("Enter your registered username: ")

    with open(FILE_NAME, "r") as file:
        users = file.readlines()

    for user in users:
        stored_username, stored_password = user.strip().split(":")
        if username == stored_username:
            print(f" Your password is: {stored_password}")
            return

    print(" Username not found. Please register.")
    register()


# ---------- Main Menu ----------
def main():
    while True:
        print("\n===== MENU =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            print(" Goodbye!")
            break
        else:
            print(" Invalid choice")


# ---------- Run Program ----------
main()
