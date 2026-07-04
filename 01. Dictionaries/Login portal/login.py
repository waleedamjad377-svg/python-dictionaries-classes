"""Supports the site login and account creation flow."""

def enter_username():
    """Prompts the user to enter a username."""
    return input("Enter username: ")

def enter_password():
    """Prompts the user to enter a password."""
    return input("Enter password: ")

def is_valid(username, password, accounts):
    """Returns True if the username and password match the accounts data."""
    if username in accounts:
        if accounts[username] == password:
            return True

    return False

def needs_account():
    """Returns True if the user says they need to create a new account."""
    has_account = input("Do you already have an account (y/n)? ")
    return has_account.lower() in ["n", "no"]

def select_new_username(accounts):
    username = enter_username()
    while username in accounts:
        print("That username is already taken; enter a unique one :)")
        username = enter_username()
    """Prompts the user to enter a username for their new account."""
    return username

def select_new_password(min_length):
    """Prompts the user to enter a password for their new account."""
    password = enter_password()
    while len(password) < min_length:
        print(f"Password must have at least {min_length} characters.")
        password = enter_password()

    return password
