from states.start_states import start, sign_up, login
from states.home_states import main_menu, home
from states.tweet_states import tweet_search, view_tweet, compose_tweet
from states.user_states import user_search, view_user, list_followers
import sys
import sqlite3
import os


def main():
    # Check if the command line arguments include the expected file
    if len(sys.argv) < 2:
        print("Error: No database file provided.")
        sys.exit(1)

    db_file = sys.argv[1]

    # Check if the file exists and can be opened with sqlite3
    if not os.path.isfile(db_file):
        print(f"Error: The file '{db_file}' does not exist.")
        sys.exit(1)

    try:
        # Try to open the database to check if it's a valid SQLite file
        with sqlite3.connect(db_file) as conn:
            conn.cursor().execute("SELECT name FROM sqlite_master LIMIT 1")
    except sqlite3.DatabaseError:
        print(f"Error: The file '{db_file}' is not a valid SQLite database.")
        sys.exit(1)

    # If the check passes, proceed with event loop
    user = None
    state = "start"
    tweet = None
    user2 = None
    reply_tweet = None
    while state != "exit":
        if state == "start":
            state = start()
        elif state == "login":
            state, user = login()
        elif state == "sign_up":
            state = sign_up()
        elif state == "home":
            state, user = home(user)
        elif state == "main_menu":
            state, user = main_menu(user)
        elif state == "tweet_search":
            state, user, tweet = tweet_search(user)
        elif state == "view_tweet":
            state, user, reply_tweet = view_tweet(user, tweet)
        elif state == "compose_tweet":
            state, user = compose_tweet(user, reply_tweet)
        elif state == "user_search":
            state, user, user2 = user_search(user)
        elif state == "view_user":
            state, user = view_user(user, user2)
        elif state == "list_followers":
            state, user, user2 = list_followers(user)
        
    print("Goodbye!")


if __name__ == "__main__":
    main()
