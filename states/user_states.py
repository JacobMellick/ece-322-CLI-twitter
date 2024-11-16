from db_functions.user_functions import get_user, follow_user, search_users, get_followers, get_paginated_followers
from db_functions.get_tweet_functions import get_recent_tweets
from helper_fns.helperfns import get_menu_choice
from exceptions.custom_exception import CustomError

def user_search(user):
    '''
    user = User object containing the logged in user's name and id
    '''
    while True:
        # present main menu
        choices = {
            "1" : "search for user",
            "2" : "return to main menu"
        }
        response = get_menu_choice("\nEnter an option to continue: ", choices)
        
        if response == "1":
            # get query
            query = input("\nEnter a search keyword (alphanumeric): ").strip()
            if not query or not query.isalnum():
                print("Invalid input. Please enter a single alphanumeric word.")
                continue
            
            # search for users matching query
            matches = search_users(query, 0)
            
            if not matches:
                print("No users found.")
                continue

        if response == "2":
            return "main_menu", user, None
        
        # handle pagination of search results
        offset = 0
        prev_offset = -1
        while True:
            matches = search_users(query, offset)

            # display users only if the offset has changed
            if prev_offset != offset:
                for val, match in enumerate(matches):
                    print(f"{val+1}. {match.display_short()}")
                prev_offset = offset

            # provide options for interacting w search results
            choices = {
                "1" : "go to previous page",
                "2" : "go to next page",
                "3" : "select user",
                "4" : "search for another user",
                "5" : "go back to the main menu"
            }

            choice = get_menu_choice("\nChoose an option: ", choices)

            # handle user input for pagination or selection
            match choice:
                case "1":
                    if offset == 0:
                        # already at first page
                        print("No previous page")
                    else:
                        offset -= 5
                case "2":
                    # check to see if there is a next page
                    if len(search_users(query , offset + 5)) == 0:
                        print("No next page")
                    else:
                        offset += 5
                case "3":
                    # select a user
                    while True:
                        selection = input("\nEnter the user number or '0' to go back: ")
                        if selection == "0":
                            break
                        if selection in [chr(x + 49) for x in range(len(matches))]:
                            return "view_user", user, matches[int(selection) - 1]
                        else:
                            print("Invalid selection. Please try again.")
                case "4":
                    return "user_search", user, None
                case "5":
                    return "main_menu", user, None


def list_followers(user):
    '''
    user = User object containing the logged in user's name and id
    '''
    print()
    followers = get_followers(user.get_id())

    # handle case where there are no follers
    if not followers:
        print("You have zero followers.")
        choices = {
            "1": "return to main menu"
        }

        response = get_menu_choice("Enter an option to continue: ", choices)
        if response == "1":
            return "main_menu", user, None

    # handle pagination
    previous_offset = -1
    offset = 0  # Start with the first set of followers
    while True:
        if offset != previous_offset:
            followers = get_paginated_followers(user.get_id(), offset)
            for i, flwer in enumerate(followers):
                print(f"FOLLOWER {i+1}: {flwer.display_short()}")
                print()
            previous_offset = offset

        # provide options for interacting w followers
        choices = {
            "1": "see top followers",
            "2": "see bottom followers",
            "3": "select follower",
            "4": "go back to followers list",
            "5": "go back to the main menu" 
            }
        
        response = get_menu_choice("Enter an option to continue.", choices)
        # handle input
        match response:
            case "1":
                if offset == 0:
                    print("Already viewing top followers")
                else:
                    offset -= 5
            case "2":
                # if no next page, do not go on
                if len(get_paginated_followers(user.get_id(), offset + 5)) == 0:
                    print("No more followers to view")
                else:
                    offset += 5
            case "3":
                # select user
                while True:
                    follower_index = input("Please enter the follower number that you would like to view: ")
                    
                    if follower_index in [chr(x + 49) for x in range(len(followers))]:
                        return "view_user", user, followers[int(follower_index) - 1] 
                    else:
                        print("Invalid response. Try again")
            case "4":
                return "list_followers", user, None
            case "5":
                return "main_menu", user, None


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
                "1" : "follow user",
                "2" : "return to main menu",
            }
            response = get_menu_choice("\nEnter an option to continue: ", choices)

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
                "1": "see newer tweets",
                "2": "see older tweets",
                "3": "follow user",
                "4": "return to main menu"
            }

            response = get_menu_choice("\nEnter an option to continue: ", choices)

            match response:
                case "1":
                    if offset == 0:
                        print("\nNo newer tweets")
                    else:
                        offset -= 3
                case "2":
                    # Check if there are more tweets before adjusting offset
                    if len(get_recent_tweets(user2.get_id(), offset + 3)) == 0:
                        print("\nNo older tweets")
                    else:
                        offset += 3
                case "3":
                    try:
                        follow_user(user.get_id(), user2.get_id())
                        print("\nUser followed")
                    except CustomError as e:
                        print(e)  # Display message if already following
                case "4":
                    return "main_menu", user


            




    
