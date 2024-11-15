from exceptions.custom_exception import CustomError
from models.Tweet import Tweet
from models.User import User
from datetime import datetime
import sqlite3
import sys


def compose(usr, text, hashtags, reply_to=None):
    '''
    usr = user posting tweet
    text = tweet text
    hashtags = list of hashtags
    reply_to = tweet ID of tweet user is responding to (Default is None)
    Output: Confirmation that tweet has been posted
    '''
    try:
       conn = sqlite3.connect(sys.argv[1])


       # Enable foreign key constraints
       conn.execute("PRAGMA foreign_keys = ON;")
       cursor = conn.cursor()


       # Generate tweet ID
       cursor.execute("SELECT MAX(tid) FROM tweets")
       tweet_id = cursor.fetchone()[0]

       if tweet_id is None:
           tweet_id = 1
       else:
           tweet_id += 1


       cursor.execute("INSERT INTO tweets (tid, writer_id, text, tdate, ttime, replyto_tid) VALUES (?, ?, ?, ?, ?, ?)",
       (tweet_id, usr, text, datetime.today().date(), datetime.now().strftime("%H:%M:%S"), reply_to)
       )

       for hashtag in hashtags:
           cursor.execute("INSERT INTO hashtag_mentions (tid, term) VALUES (?, ?)", (tweet_id, hashtag))

       conn.commit()

       return True

    except sqlite3.Error as e:
       print(f"Database error: {e}")
       raise CustomError(500, "Internal database error")


    finally:
       # Ensure the connection is closed after the operation
       if conn:
           conn.close()



def retweet(usr, tid, writer_id):
    '''
    usr = usr id of user retweeting
    tid = tweet id of tweet user is retweeting
    writer_id = id of original tweet writer
    Output: confirmation that tweet has been posted
    '''

    try:
       # Connect to the database
       conn = sqlite3.connect(sys.argv[1])


       # Enable foreign key constraints
       conn.execute("PRAGMA foreign_keys = ON;")
       cursor = conn.cursor()

       cursor.execute("INSERT INTO retweets (tid, retweeter_id, writer_id, spam, rdate) values (?, ?, ?, ?, ?)", (tid, usr, writer_id, 0, datetime.today().date()))

       conn.commit()

       return True

    except sqlite3.IntegrityError:
        # IntegrityError is raised for duplicate retweets
        raise CustomError(400, "Duplicate retweet not allowed")
    
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        raise CustomError(500, "Internal database error")

    finally:
       # Ensure the connection is closed after the operation
       if conn:
           conn.close()

