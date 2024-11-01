from db_functions.user_functions import auth_user
from exceptions.custom_exception import CustomError
from states.home_states import home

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
    password = input("Enter your password: ")
    while not password:
        print("Password cannot be empty")
        password = input("Enter your password: ")
    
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
    input("Enter your name: ")
    input("Enter your email: ")
    # TODO: Validate email
    input("Enter your phone number: ")
    # TODO: Validate phont number
    input("Enter your password: ")
    # TODO: Validate password (ensure it's strong enough)
    # TODO: Make user enter password twice

    # TODO: Insert information into db with the db_function create_user(name, email, phone, pwd)
    # TODO: Display created user's ID (prompt them to )
