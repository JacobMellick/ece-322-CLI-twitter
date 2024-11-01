from db_functions.user_functions import auth_user, create_user
from exceptions.custom_exception import CustomError
from states.home_states import home
import getpass

def start():
    '''
    Prompt user to login, signup, or exit application
    '''

    print("Welcome to Twitter!")
    valid_response = False
    response = None
    while not valid_response:
        print("Enter 1 to Login")
        print("Enter 2 to Sign Up")
        print("Enter 3 to exit application")
        response = input()

        match response:
            case "1" | "2" | "3":
                valid_response = True
            case _:
                print("Invalid Response. Try again.\n")

    match response:
        case "1":
            print()
            login()
        case "2":
            print()
            sign_up()
        case "3":
            print("Goodbye!")


def login():
    '''
    Allow user to attempt to login. Verify user-entered information is valid
    '''
    uid = input("Enter your user ID: ")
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
        home(user)
    else:
        valid_response = False
        response = None
        while not valid_response:
            print("\nEnter 1 to try again")
            print("Enter 2 to Sign Up")
            print("Enter 3 to exit application")
            response = input()
            match response:
                case "1" | "2" | "3":
                    valid_response = True
                case _:
                    print("Invalid Response. Try again.\n")

        match response:
            case "1":
                print()
                login()
            case "2":
                print()
                sign_up()
            case "3":
                print("Goodbye!")
            


def sign_up():
    name = input("Enter your name: ")
    while not name.strip():
        print("Name cannot be empty")
        name = input("Enter your name: ")
    
    email = input("Enter your email: ")
    while not email.strip():
        print("Email cannot be empty")
        email = input("Enter your email: ")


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
        print("Your user id is: ", user.get_id())
        input("Press Enter to sign in")
        login()
    else:
        print("Sign up failed")
        start()



    
    
