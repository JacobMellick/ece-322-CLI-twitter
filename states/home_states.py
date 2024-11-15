from db_functions.get_tweet_functions import get_home_tweets
from helper_fns.helperfns import get_menu_choice


def main_menu(user):
    '''
    Direct user to application endpoints
    '''
    
    # get menu selection
    valid_response = False
    response = None

    while not valid_response:
        print("\nMain Menu")
        print("1. Home")
        print("2. Tweet Search")
        print("3. Compose Tweet")
        print("4. User Search")
        print("5. List Followers")
        print("6. Logout")
        response = input("Choose an option (1-6): ").strip()
        match response:
            case "1" | "2" | "3" | "4" | "5" | "6" :
                valid_response = True
            case _:
                print("Invalid Response. Try again.\n")
    
    # route user to correct menu option
    match response:
        case "1":
            print("\nNavigating to Home")
            return "home", user
        case "2":
            print("\nNavigating to Tweet Search")
            return "tweet_search", user
        case "3":
            print("\nNavigating to Compose Tweet")
            return "compose_tweet", user
        case "4":
            print("\nNavigating to User Search")
            return "user_search", user
        case "5":
            print("\nNavigating to List Followers")
            return "list_followers", user
        case "6":
            print("\nNavigating to Logout")
            return "start", None

def home(user):
    """
    Handle the home screen after successful login.

    Parameters:
    - user: The current logged-in user object.

    Returns:
    - The next state, user
    """
    print(f"\nWelcome, {user.get_name()}!")

    # Initialize variables to keep track of page
    offset = 0
    previous_offset = -1 # to prevent redundant queries
    tweets = []

    while True:
        # get tweets only if offset has changed
        if offset != previous_offset:
            tweets = get_home_tweets(user.get_id(), offset)
        
        # handle cases where there are no tweets to display
        if not tweets:
            if offset == 0:
                print("No tweets to display.")
            else:
                print("No more tweets to display.")
            # Offer options to the user
            choices = {"1": "Go back", "2": "Main Menu"}
            response = get_menu_choice("\nWhat would you like to do?", choices)
            if response == "1":
                if offset > 0:
                    offset -= 5
                else:
                    print("You're already at the newest tweets.")
                continue
            elif response == "2":
                return "main_menu", user

        else:
            # Only display tweets if offset has changed
            if offset != previous_offset:
                print("\nRecent Tweets from Followers:")
                for tweet in tweets:
                    tweet.display_short() # display each tweet in short form

                # update offset
                previous_offset = offset
            
            # offer options when tweets are available
            choices = {
                "1": "view newer tweets",
                "2": "view older tweets",
                "3": "go to main menu",
            }
            response = get_menu_choice("\nChoose an option:", choices)

            if response == "1":
                if offset > 0:
                    # move to newer tweets
                    offset -= 5
                else:
                    # move to older tweets
                    print("No newer tweets.")
                    continue
            elif response == "2":
                # Check if there are older tweets to fetch
                if len(get_home_tweets(user.get_id(), offset + 5)) == 0:
                    print("No older tweets.")
                else:
                    # move to older tweets
                    offset += 5
            elif response == "3":
                # exit to main menu
                return "main_menu", user