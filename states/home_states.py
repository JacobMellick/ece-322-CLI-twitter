from db_functions.get_tweet_functions import get_home_tweets
from helper_fns.helperfns import get_menu_choice


def main_menu(user):
    valid_response = False
    response = None

    while not valid_response:
        print("Main Menu")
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

    match response:
        case "1":
            print("Navigating to Home")
            return "home", user
        case "2":
            print("Navigating to Tweet Search")
            return "tweet_search", user
        case "3":
            print("Navigating to Compose Tweet")
            return "compose_tweet", user
        case "4":
            print("Navigating to User Search")
            return "user_search", user
        case "5":
            print("Navigating to List Followers")
            return "list_followers", user
        case "6":
            print("Navigating to Logout")
            return "start", None

def home(user):
    """
    Handle the home screen after successful login.

    Parameters:
    - user: The current logged-in user object.

    Returns:
    - The next state.
    """
    print(f"Welcome, {user.get_name()}!")

    offset = 0
    offset_changed = True
    tweets = []

    while True:
        if offset_changed:
            tweets = get_home_tweets(user.get_id(), offset)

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
                    offset_changed = True
                else:
                    print("You're already at the newest tweets.")
                    offset_changed = False
                continue
            elif response == "2":
                return "main_menu", user

        else:
            if offset_changed:
                print("\nRecent Tweets from Followers:\n")
                for tweet in tweets:
                    tweet.display_short()

            choices = {
                "1": "View newer tweets",
                "2": "View older tweets",
                "3": "Main Menu",
            }
            response = get_menu_choice("\nChoose an option:", choices)

            if response == "1":
                if offset > 0:
                    offset -= 5
                    offset_changed = True
                else:
                    offset_changed = False
                    print("No newer tweets.\n")
                    continue
            elif response == "2":
                if len(get_home_tweets(user.get_id(), offset + 5)) == 0:
                    offset_changed = False
                    print("No older tweets\n")
                else:
                    offset_changed = True
                    new_offset += 5
            elif response == "3":
                return "main_menu", user