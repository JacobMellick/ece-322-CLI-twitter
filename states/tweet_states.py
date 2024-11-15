from db_functions.get_tweet_functions import get_tweet, search_tweets
from db_functions.create_tweet_functions import retweet, compose
from helper_fns.helperfns import get_menu_choice
from exceptions.custom_exception import CustomError

def tweet_search(user):
    '''
    user = User object containing the logged in user's name and id
    '''
    string = input("Enter keywords to search (preceeded by '#' if searching for a hashtag): ").split()
    hashtags = []
    keywords = []
    for item in string:
        if item[0] == '#':
            hashtags.append(item[1:].lower())  # not including the hashtag character in the list for ease of search
        else:
            keywords.append(item.lower())

    offset = 0  # Start with the first set of tweets (0-4)
    while True:
        tweet_results, total_count = search_tweets(hashtags, keywords, offset)

        if tweet_results:  # Check if there are tweets to display
            for row in tweet_results:
                print(f"Tweet ID: {row[0]}, Text: {row[1]}, Date: {row[2]}")

        else:
            print("No more results available.")
            break

        # Check if there are more results 
        if offset + 5 < total_count:
            choices = {
                "1": "See more tweets",
                "2": "Select tweet",
                "3": "Go back to search",
                "4": "Go back to the main menu" 
                }
            response = get_menu_choice("Enter an option to continue.", choices)
            match response:
                case "1":
                    try:
                        offset += 1
                        tweet_results, total_count = search_tweets(hashtags, keywords, offset)
                    except:
                        print("Could not fetch other tweets.")
                case "2":
                    tweet_id = int(input("Please enter the tweet ID that you would like to view: "))
                    tweet = get_tweet(tweet_id)  # Fetch the full tweet object
                    return "view_tweet", user, tweet 
                case "3":
                    return "tweet_search", user, None
                case "4":
                    return "main_menu", user, None

        else:
            print("No more results available.")
            choices = {
                "1": "Select tweet",
                "2": "Go back to search",
                "3": "Go back to the main menu"
                }
            response = get_menu_choice("Enter an option to continue.", choices)
            match response:
                case "1":
                    tweet_id = int(input("Please enter the tweet ID that you would like to view: "))
                    tweet = get_tweet(tweet_id)  # Fetch the full tweet object
                    return "view_tweet", user, tweet 
                case "2":
                    return "tweet_search", user, None
                case "3":
                    return "main_menu", user, None


def view_tweet(user, tweet):
    '''
    user = User object containing the logged in user's name and id
    tweet = The tweet to be viewed
    '''

    tweet = get_tweet(tweet.get_id())

    tweet.display_long()

    choices = {
        "1": "Retweet this Tweet",
        "2": "Reply to this Tweet",
        "3": "Return to the Main Menu"
    }

    response = get_menu_choice("Enter an option to continue.", choices)

    match response:
        case "1":
            try:
                retweet(user.get_id(), tweet.get_id(), tweet.get_writer_id())
                print("Tweet Retweeted\n")
            except CustomError as e:
                print("You've already retweeted this tweet!\n")

            choices = {
            "1": "Reply to this Tweet",
            "2": "Return to the Main Menu"
            }
            response = get_menu_choice("Enter an option to continue.", choices)
            if response == "1":
                return "compose_tweet", user, tweet
            else:
                return "main_menu", user, None
        case "2":
            return "compose_tweet", user, tweet
        case "3":
            return "main_menu", user, None


def compose_tweet(user, reply_to=None):
    '''
    user = User object containing the logged in user's name and id
    reply_to = the tweet the user is replying to (default is none, indicating that the user is not replying to any tweet)
    '''
    tweet_text = input("Enter tweet text: ")
    tweet_words = tweet_text.split()
    hashtags_list = []
    hashtags_valid = True
    for word in tweet_words:
        if word[0] == '#':
            if word[0] in hashtags_list:
                hashtags_valid = False
            else:
                hashtags_list.append(word)
    if hashtags_valid == True:
        while True:
            user_input = input("Confirm you wish to post tweet:\n1 for Yes\n2 for No\n> ")
            
            # Check if the input is blank
            if not user_input.strip():
                print("Input can't be blank. Please try again.")
                continue
            
            # Check if input is valid
            if user_input == '1':
                print("Tweet confirmed for posting.")
                compose(user, tweet_text, reply_to)
                while True:
                    user_navigation = input("Would you like to post another tweet? \n1 for Yes\n2 for No\n")
                    if not user_input.strip():
                        print("Input can't be blank. Please try again.")
                        continue


            elif user_input == '2':
                print("Tweet canceled.")
                break
            else:
                print("Invalid input. Please enter 1 for Yes or 2 for No.")
    else:
        print("Invalid tweet, you cannot use repeated hashtags.")

