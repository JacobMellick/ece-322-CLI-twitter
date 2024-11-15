from db_functions.user_functions import auth_user, create_user
from exceptions.custom_exception import CustomError
import getpass
from helper_fns.helperfns import get_menu_choice
import re

def start():
    '''
    Prompt user to login, signup, or exit application
    '''

    print("\nWelcome to Twitter!")
    
    choices = {
        "1": "Login",
        "2": "Sign Up",
        "3": "exit application"
    }

    response = get_menu_choice("Enter an option to continue", choices)
    

    match response:
        case "1":
            return "login"
        case "2":
            return "sign_up"
        case "3":
            return "exit"


def login():
    '''
    Allow user to attempt to login. Verify user-entered information is valid
    '''
    uid = input("\nEnter your user ID: ")
    while not uid:
        print("User ID cannot be empty")
        uid = input("Enter your user ID: ")

    password = getpass.getpass("Enter your password: ")
    while not password:
        print("Password cannot be empty")
        password = getpass.getpass("Enter your password: ")
    
    user = None
    try:
        user = auth_user(uid, password)
    except CustomError as e:
        if e.code == 404:
            print("No user with that ID found")
        elif e.code == 401:
            print("Incorrect password")
        else:
            print("Database error")
    
    if user:
        print("Logged in\n")
        return "home", user
    else:
        choices = {
            "1": "try again",
            "2": "Sign Up",
            "3": "exit application"
        }
        response = get_menu_choice("Enter an option to continue", choices)

        match response:
            case "1":
                return "login", None
            case "2":
                return "sign_up", None
            case "3":
                return "exit", None
            


def sign_up():
    name = input("\nEnter your name: ")
    while not name.strip():
        print("Name cannot be empty")
        name = input("Enter your name: ")
    
    email = input("Enter your email: ")
    email_regex = r".+@.+\..+"
    while not re.match(email_regex, email):
        print("Invalid email format. Please enter a valid email (e.g., user@example.com).")
        email = input("Enter your email: ").strip()


    phone_number = input("Enter your phone number: ")
    while not (len(phone_number) == 10 and phone_number.isdigit()):
        print("Error: Phone number must be in the format XXXXXXXXXX")
        phone_number = input("Enter your phone number: ")
    
    valid_password = False
    password = None
    while not valid_password:
        password1 = getpass.getpass("Enter your password (minimum 5 characters): ")
        # Check if the password length is at least 5 characters
        if len(password1) < 5:
            print("Error: Password must be at least 5 characters long.")
            continue
        
        password2 = getpass.getpass("Re-enter your password: ")
        
        if password1 != password2:
            print("Error: Passwords do not match. Please try again.")
        else:
            valid_password = True
            password = password1
            print("Password accepted.")
    
    user = None

    try:
        user = create_user(name, email, phone_number, password)
    except CustomError as e:
        if e.code == 400:
            print("Error creating user")
        elif e.code == 500:
            print("Database Error")
    
    if user:
        print(f"\nYour user id is: {user.get_id()}")
        input("Press Enter to sign in")
        return "login"
    else:
        print("Sign up failed")
        return "start"



    
    
