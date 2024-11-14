from db_functions.user_functions import get_user, follow_user
from db_functions.get_tweet_functions import get_recent_tweets
from helper_fns.helperfns import get_menu_choice
from exceptions.custom_exception import CustomError

def user_search(user):
    '''
    user = User object containing the logged in user's name and id
    '''
    pass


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


            




    
