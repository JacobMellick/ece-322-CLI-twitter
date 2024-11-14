from db_functions.user_functions import get_home_tweets
print(get_home_tweets("1", "No newer tweets."))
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
            return user
        case "2":
            print("Navigating to Tweet Search")
            return user
        case "3":
            print("Navigating to Compose Tweet")
            return user
        case "4":
            print("Navigating to User Search")
            return user
        case "5":
            print("Navigating to List Followers")
            return user
        case "6":
            print("Navigating to Logout")
            return None

def home(user):
    print("Welcome, "+ user.get_name() + "!")
    offset = 0
    limit = 5
    while True:
        tweets = get_home_tweets(user.get_id(), offset, limit)
        if not tweets:
            print("No tweets to display.")
            break
        
        print("Recent Tweets from Followers")
       
        for i, tweet in enumerate(tweets, start = 1):
            print(f"{i}. {tweet['content']} (by {tweet['author_name']} on {tweet['date']})")

        valid_response = False
        response = None

        while not valid_response:
            print("\nEnter 1 to view newer tweets")
            print("Enter 2 to view older tweets")
            print("Enter 3 to go to Main Menu")
            response = input("Choose an option (1-3): ").strip()
            match response:
                case "1" | "2" | "3":
                    valid_response = True
                case _:
                    print("Invalid Response. Try again.\n")

        match response:
            case "1":
                if offset == 0:
                    print("No newer tweets.\n")
                else:
                    offset -= limit
            case "2":
                if len(tweets) < limit:
                    print("No older tweets.\n")
                else:
                    offset += limit
            case "3":
                print("\nReturning to Main Menu\n")
                return main_menu(user)