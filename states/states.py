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

        if response > 3 or response < 1:
            print("Invalid response")
            continue

        match response:
            case 1:
                login()
            case 2:
                sign_up()
            case 3:
                print("Goodbye!")
                return



def login():
    print("Selected login")

def sign_up():
    print("Selected sign up")

def main_menu(User):
    pass

def search():
    pass
