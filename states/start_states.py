from db_functions.user_functions import auth_user, create_user
from exceptions.custom_exception import CustomError
import getpass
from helper_fns.helperfns import get_menu_choice
import re

def start():
    '''
    Prompt user to login, signup, or exit application
    '''
    
    # Greet user
    print("\nWelcome to Twitter!\n")
    
    choices = {
        "1": "Login",
        "2": "Sign Up",
        "3": "exit application"
    }

    # Get valid response
    response = get_menu_choice("Enter an option to continue", choices)
    
    # Direct user based on response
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
    # Get user ID
    uid = input("\nEnter your user ID: ")
    while not uid:
        print("User ID cannot be empty")
        uid = input("Enter your user ID: ")

    # Get Password with getpass
    password = getpass.getpass("Enter your password: ")
    while not password:
        print("Password cannot be empty")
        password = getpass.getpass("Enter your password: ")

    # get user if user exists        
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
    
    # if user found, direct to home
    if user:
        print("Logged in\n")
        return "home", user
    else:
        choices = {
            "1": "try again",
            "2": "Sign Up",
            "3": "exit application"
        }

        # display user menu
        response = get_menu_choice("Enter an option to continue", choices)

        match response:
            case "1":
                return "login", None
            case "2":
                return "sign_up", None
            case "3":
                return "exit", None
            


def sign_up():
    '''
    Sign up page for new user
    '''

    # get user's name
    name = input("\nEnter your name: ")
    while not name.strip():
        print("Name cannot be empty")
        name = input("Enter your name: ")
    
    # get and validate user's email
    email = input("Enter your email: ")
    email_regex = r".+@.+\..+"
    while not re.match(email_regex, email):
        print("Invalid email format. Please enter a valid email (e.g., user@example.com).")
        email = input("Enter your email: ").strip()

    # get and validate user's phone number
    phone_number = input("Enter your phone number: ")
    while not (len(phone_number) == 10 and phone_number.isdigit()):
        print("Error: Phone number must be in the format XXXXXXXXXX")
        phone_number = input("Enter your phone number: ")
    
    # get and validate password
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

    # create user with inputted info
    try:
        user = create_user(name, email, phone_number, password)
    except CustomError as e:
        if e.code == 400:
            print("Error creating user")
        elif e.code == 500:
            print("Database Error")
    
    # if user is created, display user id
    if user:
        print(f"\nYour user id is: {user.get_id()}")
        input("Press Enter to sign in")
        return "login"
    else:
        print("Sign up failed")
        return "start"



    
    
