import json
def save_password(login, password):
    with open("password.jason", "w") as file:
        json.dump(login, file)
        json.dump(password, file)
login = input("enter the login")
password = input("enter the password:")
save_password(login, password)

