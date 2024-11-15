from db_functions.get_tweet_functions import get_tweet, search_tweets
from db_functions.create_tweet_functions import retweet, compose
from helper_fns.helperfns import get_menu_choice
from exceptions.custom_exception import CustomError

def tweet_search(user):
    '''
    user = User object containing the logged in user's name and id
    '''
    string = input("\nEnter keywords to search (preceeded by '#' if searching for a hashtag): ").split()
    hashtags = []
    keywords = []
    for item in string:
        if item[0] == '#':
            hashtags.append(item.lower())
        else:
            keywords.append(item.lower())

    tweet_results = search_tweets(hashtags, keywords, 0)

    if not tweet_results:
        print("No tweets found")
        choices = {
            "1": "try another query",
            "2": "return to main menu"
        }

        response = get_menu_choice("Enter an option to continue: ", choices)
        if response == "1":
            return "tweet_search", user, None
        else:
            return "main_menu", user, None

    previous_offset = -1
    offset = 0  # Start with the first set of tweets
    while True:
        if offset != previous_offset:
            tweet_results = search_tweets(hashtags, keywords, offset)
            for i, tweet in enumerate(tweet_results):
                print(f"TWEET {i+1}: ")
                tweet.display_short()
            previous_offset = offset

        
        choices = {
            "1": "see newer tweets",
            "2": "see older tweets",
            "3": "select tweet",
            "4": "go back to search",
            "5": "go back to the main menu" 
            }
        
        response = get_menu_choice("Enter an option to continue.", choices)
        match response:
            case "1":
                if offset == 0:
                    print("Already viewing newest tweets")
                else:
                    offset -= 5
            case "2":
                if len(search_tweets(hashtags,keywords, offset + 5)) == 0:
                    print("No more tweets to view")
                else:
                    offset += 5
            case "3":
                while True:
                    tweet_index = input("Please enter the tweet number that you would like to view: ")
                    
                    if tweet_index in [chr(x + 49) for x in range(len(tweet_results))]:
                        return "view_tweet", user, tweet_results[int(tweet_index) - 1] 
                    else:
                        print("Invalid response. Try again")
            case "4":
                return "tweet_search", user, None
            case "5":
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
                if e.code == 400:
                    print("You've already retweeted this tweet!\n")
                else:
                    print("Database error")
                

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
    tweet_text = input("\nEnter tweet text: ")
    if len(tweet_text) == 0:
        print("Tweet cannot be blank. Try again")
        return "compose_tweet", user
    tweet_words = tweet_text.split()
    hashtags_list = []
    hashtags_valid = True
    for word in tweet_words:
        if word[0] == '#':
            if word.lower() in hashtags_list or len(word) == 1:
                hashtags_valid = False
            else:
                hashtags_list.append(word.lower())

    if hashtags_valid == True:
        while True:
            choices = {
                "1": "post tweet",
                "2": "discard tweet"
            }

            user_input = get_menu_choice("Confirm you wish to post tweet.", choices)
            
            # Check if input is valid
            if user_input == '1':
                if compose(user.get_id(), tweet_text, hashtags_list, reply_to.get_id() if reply_to else None):
                    print("Tweet posted")
                    input("Press enter to continue")
            else:
                print("Tweet discarded")
                input("Press enter to continue to main menu")
            
            return "main_menu", user

                
    else:
        print("Invalid hashtags.")
        return "compose_tweet", user

