import models.User as User


def start():
    '''
    Prompt user to login, signup, or exit application
    '''

    print("Welcome to Twitter!")
    while True:
        print("Enter 1 to Login")
        print("Enter 2 to Sign Up")
        print("Enter 3 to exit application")
        response = input()

        match response:
            case "1":
                print()
                login()
            case "2":
                print()
                sign_up()
            case "3":
                print("Goodbye!")
                return
            case _:
                print("Invalid Response\n")
                continue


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
