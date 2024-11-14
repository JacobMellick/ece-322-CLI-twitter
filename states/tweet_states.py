from db_functions.get_tweet_functions import get_tweet
from db_functions.create_tweet_functions import retweet
from helper_fns.helperfns import get_menu_choice

def tweet_search(user):
    '''
    user = User object containing the logged in user's name and id
    '''
    pass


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
                retweet(user.get_id(), tweet.get_id())
                print("Tweet Retweeted")
            except:
                print("Retweet failed")
            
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
    pass
