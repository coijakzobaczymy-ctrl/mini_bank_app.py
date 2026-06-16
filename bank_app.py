from pyfiglet import figlet_format
import datetime
#ASCII art text generator
import json

with open("users.json") as load:
    users = json.load(load)

separator = "_" * 50

#_______________________________________________________________________________________________________________________

def save_users():
    with open("users.json", "w", ) as dump:
        json.dump(users, dump, indent=4)

#_______________________________________________________________________________________________________________________

def get_time():
    return datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")

#_______________________________________________________________________________________________________________________

def first_look():
    print("Welcome to the bank app")
    print("1 - login")
    print("2 - register")
    print("3 - exit")
    action = input("What do you want to do? ")
    while action not in ["1", "2", "3"]:
        print("Wrong action")
        action = input("Please enter your action again: ")
    if action == "1":
        figlet_login = figlet_format("Login", font = "Sub-Zero")
        display_logo(figlet_login)
        login()
    elif action == "2":
        figlet_input = figlet_format("registration", font="Slant")
        display_logo(figlet_input)
        registration()
    elif action == "3":
        figlet_input = figlet_format("Good-Bye", font="Train")
        display_logo(figlet_input)
        return False
    return True

#_______________________________________________________________________________________________________________________

def display_logo(figlet_input):
    print(separator)
    print(figlet_input)

#_______________________________________________________________________________________________________________________

def profile_menu(username):
    figlet_input = figlet_format(username, font="Soft")
    display_logo(figlet_input)
    while True:
        profile_action = input("1 - deposit\n2 - withdraw\n3 - take a loan\n4 - Loan repayment\n5 - Check your cash\n6 - check your bank history\n7 - Exit\nTell me, what do you want to do: ")
        #actions
        while profile_action not in ["1", "2", "3", "4", "5", "6", "7"]:
            print("Wrong action")
            profile_action = input("Please enter your action again: ")
        if profile_action == "1":
            deposit_value = input("Please enter your deposit amount: ")
            while not deposit_value.isdigit():
                print("You have to enter a number")
                deposit_value = input("Please enter your deposit amount again: ")
            new_value = users[username]['cash'] + int(deposit_value)
            users[username]['cash'] = new_value
            print(f"You have successfully deposited. Now you have {new_value} $")
            message = str(get_time()) + f' - deposit: {deposit_value}'
            users[username]["history"].append(message)
            save_users()
        elif profile_action == "2":
            withdraw_value = input("Please enter your withdraw amount: ")
            while not withdraw_value.isdigit():
                print("You have to enter a number")
                withdraw_value = input("Please enter your deposit amount again: ")
            if int(withdraw_value) > users[username]['cash']:
                print("You cannot withdraw more cash then you have")
            else:
                new_value = users[username]['cash'] - int(withdraw_value)
                users[username]['cash'] = new_value
                print(f"You have successfully withdred. Now you have {new_value} $")
                message = str(get_time()) + f' - withdraw: {withdraw_value}'
                users[username]["history"].append(message)
                save_users()
        elif profile_action == "3":
            accurate_loan = int(users[username]['cash'] / 2) - users[username]['loan']
            print(f'You can take a loan for only {accurate_loan} cash left $')
            loan_value = input("Please enter your loan amount: ")
            while True:
                while not loan_value.isdigit():
                    print("You have to enter a number")
                    loan_value = input("Please enter your deposit amount again: ")
                loan_value_int = int(loan_value)

                if 1 <= loan_value_int <= accurate_loan:
                    new_value = users[username]['loan'] + loan_value_int
                    users[username]['loan'] = new_value
                    print(f"Your loan, now is {users[username]['loan']} to pay")
                    message = str(get_time()) + f' - loan: {loan_value}'
                    users[username]["history"].append(message)
                    save_users()
                    break
                else:
                    loan_value = input(f"Your loan have to be below {accurate_loan} $\nTry again: ")
        elif profile_action == "4":
            print(f"You have {users[username]['loan']} to pay")
            while True:
                loan_pay = input("Please enter cash you want to pay: ")
                if not loan_pay.isdigit():
                    print("Please enter a number.")
                    continue
                if int(loan_pay) <= users[username]['loan']:
                    users[username]['loan'] -= int(loan_pay)
                    print(f"You have {users[username]['loan']} left to pay")
                    message = str(get_time()) + f' - repay a loan: {loan_pay}'
                    users[username]["history"].append(message)
                    save_users()
                    break
                if int(loan_pay) > users[username]['cash']:
                    print("You cannot pay more cash then you have")
                    continue
                elif int(loan_pay) > users[username]['loan']:
                    print("You can't be charity fundation. Give amount of cash in range of your loan.")
                    continue
        elif profile_action == "5":
            print(f"Now you have {users[username]['cash']} cash")
        elif profile_action == "6":
            for element in users[username]['history']:
                print(element)
        elif profile_action == "7":
            figlet_input = figlet_format("Good-Bye", font="Train")
            display_logo(figlet_input)
            return

#_______________________________________________________________________________________________________________________

def registration():
    print("Welcome in registration window")
    print("You have to use only letters.\nUse at least 4")
    while True:
        username = input("Please enter your username: ")
        if len(username) < 4:
            print("You have to include at least 4 letters")
        elif not username.isalpha():
            print("You have to enter only letters")
        else:
            if username in users:
                print("This username is already registered")
            else:
                while True:
                    password = input("Please enter your password: ")
                    if len(password) < 4:
                        print("You have to include at least 4 letters")
                    else:
                        print(f"Congratulation {username} You have successfully registered")
                        users[username] ={"password": password, "cash": 200, "loan": 0, "history": []}
                        save_users()
                        print("Thank you for registering in our bank!")
                        print("We are giving you 200$ for free!")
                        print("What you want to do?\n1 - login\n2 - exit")
                        action = input("Please enter your action: ")
                        while action.isdigit() == False and action != "1" and action != "2" :
                            action = input("Please enter your action again: ")
                        if action == "1":
                            login()
                            break
                        elif action == "2":
                            figlet_input = figlet_format("Good-Bye", font="Train")
                            display_logo(figlet_input)
                            return
                return


#_______________________________________________________________________________________________________________________

def login():
    print("Welcome in login section")
    print("You have only 3 attempts to login")
    for attempt in range(1, 4):
        username = input("Please enter your username: ")
        password = input("Please enter your password: ")
        if username in users and users[username]['password'] == password:                         # users.get(Key) between brackets is name, key from dictionary
            print("Welcome " + username)
            print("You have successfully logged in")
            print(f"You have {users[username]['cash']} cash left")
            break
        else:
            remaining_attempts = 3 - attempt
            if remaining_attempts > 0:
                print("Wrong username or password")
                print(f"You have {remaining_attempts} attempts left")
    else:
        print("Too many attempts")
        return
    profile_menu(username)

#_______________________________________________________________________________________________________________________

while True:
    if not first_look():
        break
