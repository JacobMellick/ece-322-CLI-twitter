from db_functions.user_functions import get_user, follow_user, search_users
from db_functions.get_tweet_functions import get_recent_tweets
from helper_fns.helperfns import get_menu_choice
from exceptions.custom_exception import CustomError

def user_search(user):
    '''
    user = User object containing the logged in user's name and id
    '''
    while True:
        choices = {
            "1" : "Search Query",
            "2" : "Return to Main Menu"
        }
        response = get_menu_choice("Enter an option to continue: ", choices)
        
        if response == "1":
            query = input("Enter a search keyword (alphanumeric): ").strip()
            if not query or not query.isalnum():
                print("Invalid input. Please enter a single alphanumeric word.")
                continue
            matches = search_users(query)
            matches.sort(key = lambda u: (query.lower() not in u.name.lower(), len(u.name)))
            if not matches:
                print("No users found.")
                continue

        if response == "2":
            return "main_menu", user
        
        page = 0
        while True:
            start = page * 5
            end = start + 5
            current_results = matches[start:end]
            print("\nSearch results:")
            for i, u in enumerate(current_results):
                print(f"{i + 1}. User ID: {u.user_id}, Name: {u.name}")
            
            choices = {
                "1" : lambda: page - 1 if page > 0 else page,
                "2" : lambda: page + 1 if end < len(matches) else page,
                "3" : "select_user",
                "4" : "back_to_search",
                "5" : "main_menu"
            }

            print("\nOptions: ")
            if page > 0:
                print("1: Previous Page")
            if end < len(matches):
                print("2: Next Page")
            print("3: Select a user")
            print("4: Back to search")
            print("5: Main Menu")

            choice = get_menu_choice("Choose an option: ", choices)

            match choice:
                case "1":
                    page = choices["1"]()
                case "2":
                    page = choices["2"]()
                case "3":
                    while True:
                        try:
                            selection = int(input("Enter the user number or '0' to go back: "))
                            if selection == 0:
                                break
                            if 1 <= selection <= len(current_results):
                                selected_user = current_results[selection - 1]
                                return "view_user", user, selected_user
                            else:
                                print("Invalid selection. Please try again.")
                        except ValueError:
                            print("Invalid input. Please enter a number.")
                case "4":
                    break
                case "5":
                    return "main_menu", user
                case _:
                    print("Invalid choice. Please try again.")


def list_followers(user):
    '''
    user = User object containing the logged in user's name and id
    '''
    pass


def view_user(user, user2):
    '''
    user = User object containing the logged-in user's name and id
    user2 = the User object 'user' wants to view
    '''

    # Get full user details for the target user
    user2 = get_user(user2.get_id())

    # Display user2's details
    user2.display()

    offset = 0
    previous_offset = -1
    recent_tweets = []

    while True:
        # Fetch recent tweets if offset has changed
        if offset != previous_offset:
            recent_tweets = get_recent_tweets(user2.get_id(), offset)
        
        # No tweets to display
        if not recent_tweets:
            print("No tweets to display")
            choices = {
                "1": "Follow User",
                "2": "Return to Main Menu",
            }
            response = get_menu_choice("Enter an option to continue: ", choices)

            if response == "1":
                try:
                    follow_user(user.get_id(), user2.get_id())
                    print("User followed")
                except CustomError as e:
                    print(e)  # Display message if already following
            else:
                return "main_menu", user
        
        # Tweets to display
        else:
            if offset != previous_offset:
                print("Most recent tweets:")
                for tweet in recent_tweets:
                    tweet.display_short()
                previous_offset = offset
            
            choices = {
                "1": "See newer tweets",
                "2": "See older tweets",
                "3": "Follow user",
                "4": "Return to main menu"
            }

            response = get_menu_choice("Enter an option to continue: ", choices)

            match response:
                case "1":
                    if offset == 0:
                        print("No newer tweets")
                    else:
                        offset -= 3
                case "2":
                    # Check if there are more tweets before adjusting offset
                    if len(get_recent_tweets(user2.get_id(), offset + 3)) == 0:
                        print("No older tweets")
                    else:
                        offset += 3
                case "3":
                    try:
                        follow_user(user.get_id(), user2.get_id())
                        print("User followed")
                    except CustomError as e:
                        print(e)  # Display message if already following
                case "4":
                    return "main_menu", user


            




    
