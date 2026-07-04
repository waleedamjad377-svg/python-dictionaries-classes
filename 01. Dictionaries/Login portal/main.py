import login
import users

# Skip to the login step if the user already has an account.
if login.needs_account():
    print("--- Create an account ---")
    new_username = login.select_new_username(users.accounts)
    new_password = login.select_new_password(8)

    users.accounts[new_username] = new_password

# Users have three login attempts before they're locked out.
for attempt in range(3):
    print("--- Log in ---")
    username = login.enter_username()
    password = login.enter_password()

    if login.is_valid(username, password, users.accounts):
        print("Logged in.")
        break
