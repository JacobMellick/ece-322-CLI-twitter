import models.User as User


def start():
    '''
    Prompt user to login, signup, or exit application
    '''
    valid_response = False
    print("Welcome to Twitter!")
    while not valid_response:
        print("Enter 1 to Login")
        print("Enter 2 to Sign Up")
        print("Enter 3 to exit application")
        response = input()

        if not response or len(response) > 1 or ord(response) > 51 or ord(response) < 49:
            print("Invalid response\n")
            continue

        match response:
            case "1":
                login()
            case "2":
                sign_up()
            case "3":
                print("Goodbye!")
        valid_response = True


def login():
    input("Enter your username: ")
    # TODO: check if user exists in db
    input("Enter your password: ")
    # TODO: check if password is correct (if error, send user back to login screen)
    # TODO: if username and password are correct, send user to main menu
    # main_menu(user)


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


def main_menu(User):
    pass


def search():
    pass
