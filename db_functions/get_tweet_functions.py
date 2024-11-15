from exceptions.custom_exception import CustomError
from models.Tweet import Tweet
from models.User import User
from datetime import datetime
import sqlite3
import sys


def get_tweet(tweet_id):
    '''
    tweet_id = tid in tweets table
    This function returns a given tweet's details
    Note: Use datetime for tweet date
    Output: Tweet object containing: 
    1. tweet writer's id (writer): str
    2. tweet writer's name (name): str
    3. tweet text (text): str
    4. tweet date (tdate): datetime
    5. number of replies to the tweet (num_replies): int (Hint: use get_num_replies)
    6. number of times the tweet has been retweeted (num_retweets): int (Hint: use get_num_retweets)
    '''
    try:
        # Connect to the database
        conn = sqlite3.connect(sys.argv[1])

        # Enable foreign key constraints
        conn.execute("PRAGMA foreign_keys = ON;")
        
        cursor = conn.cursor()

        # Get number of replies and retweets with helper functions
        num_replies = get_num_replies(tweet_id)
        num_retweets = get_num_retweets(tweet_id)

        cursor.execute("""
            SELECT 
                t.writer_id,
                u.name,
                t.text,
                t.tdate || ' ' || t.ttime AS datetime
            FROM tweets t
            JOIN users u on t.writer_id = u.usr
            WHERE t.tid = ?
        """, (tweet_id,))

        tweet = cursor.fetchone()

        writer_id = tweet[0]
        writer_name = tweet[1]
        text = tweet[2]
        date = tweet[3]

        return Tweet(
            tid=tweet_id,
            writer_id=writer_id,
            writer_name=writer_name,
            text=text,
            date=date,
            num_replies=num_replies,
            num_retweets=num_retweets
        )
        
        
    except sqlite3.Error as e:
        print("Database error:", e)
    
    finally:
        # Ensure the connection is closed after the operation
        if conn:
            conn.close()
        


def get_recent_tweets(usr, offset):
    '''
    usr = user id of tweet writer
    Note: use datetime
    Output: List of user's three most recent tweets (Tweet objects)
    '''
    tweets = []

    try:
        # Connect to the database
        conn = sqlite3.connect(sys.argv[1])

        # Enable foreign key constraints
        conn.execute("PRAGMA foreign_keys = ON;")
        
        cursor = conn.cursor()

        cursor.execute("""
                       SELECT 
                            t.tid,
                            t.writer_id,
                            u.name,
                            t.text,
                            t.tdate || ' ' || t.ttime AS datetime
                       FROM tweets t
                       JOIN users u on t.writer_id = u.usr
                       WHERE t.writer_id = ?
                       ORDER BY datetime DESC
                       LIMIT 3 OFFSET ? 
                       """, (usr,offset,))
        
        rows = cursor.fetchall()

        for row in rows:
            tid = row[0]
            writer_id = row[1]
            writer_name = row[2]
            text = row[3]
            date = row[4]
            

            tweets.append(Tweet(
                tid = tid,
                writer_id=writer_id,
                writer_name=writer_name,
                text=text,
                date=date
            ))
        return tweets

        
    except sqlite3.Error as e:
        print("Database error:", e)
        return []
    
    finally:
        # Ensure the connection is closed after the operation
        if conn:
            conn.close()



def get_home_tweets(usr, offset):
    """
    Fetch tweets and retweets for the home timeline of the user.

    Parameters:
    - usr: The ID of the current user (from the users table).
    - offset: The offset (0 for the first page, 5 for second, and so on).
    - limit: The maximum number of tweets to return.

    Returns:
    - A list of Tweet objects.
    """
    tweets = []

    try:
        # Connect to the database
        conn = sqlite3.connect(sys.argv[1])

        # Enable foreign key constraints
        conn.execute("PRAGMA foreign_keys = ON;")
        
        cursor = conn.cursor()

        # Fetch the IDs of users the current user follows
        cursor.execute("""
            SELECT flwee FROM follows WHERE flwer = ?
        """, (usr,))
        following_ids = [row[0] for row in cursor.fetchall()]

        if not following_ids:
            print("You are not following anyone.")
            return []

        # Prepare placeholders for SQL IN clause
        placeholders = ','.join('?' * len(following_ids))

        parameters = following_ids + following_ids + [offset]

        # Fetch Tweets Posted by Those Users
        cursor.execute(f"""
            SELECT * FROM (
                SELECT
                    t.tid,
                    t.writer_id,
                    u.name AS writer_name,
                    t.text,
                    t.tdate || ' ' || t.ttime AS datetime,
                    0 AS is_retweet,
                    NULL AS retweeter_id,
                    NULL AS retweeter_name,
                    NULL AS retweet_tweet_time
                FROM tweets t
                JOIN users u ON t.writer_id = u.usr
                WHERE t.writer_id IN ({placeholders})

                UNION

                SELECT
                    rt.tid,
                    t.writer_id,
                    u1.name AS writer_name,
                    t.text,
                    rt.rdate AS datetime,
                    1 AS is_retweet,
                    rt.retweeter_id,
                    u2.name AS retweeter_name,
                    t.tdate || ' ' || t.ttime AS retweet_tweet_time
                FROM retweets rt
                JOIN tweets t on rt.tid = t.tid
                JOIN users u1 on t.writer_id = u1.usr
                JOIN users u2 on rt.retweeter_id = u2.usr 
                WHERE rt.retweeter_id IN ({placeholders})
            )
            ORDER BY datetime DESC
            LIMIT 5 OFFSET ?
        """, parameters)

        # Get Tweets
        tweet_rows = cursor.fetchall()

        # Create Tweet Objects
        for row in tweet_rows:
            tid = row[0]
            writer_id = row[1]
            writer_name = row[2]
            text = row[3]
            date = row[4] if row[5] == 0 else row[8]
            is_retweet = False
            retweeter_id = row[6]
            retweeter_name = row[7]
            retweet_date =  row[4] if row[5] == 1 else row[8]
            
            if row[5] == 1:
                is_retweet = True

            tweet = Tweet(
                tid=tid,
                writer_id=writer_id,
                writer_name=writer_name,
                text=text,
                date=date,
                is_retweet=is_retweet,
                retweeter_id=retweeter_id,
                retweeter_name=retweeter_name,
                retweet_date=retweet_date
            )
            tweets.append(tweet)

        conn.close()
        return tweets

    except sqlite3.Error as e:
        print("Database error:", e)
        return []
    
    finally:
        # Ensure the connection is closed after the operation
        if conn:
            conn.close()

def search_tweets(hashtags, keywords, offset):
    '''
    hashtags = list of hashtags to search (Can be empty)
    keywords = list of keywords to search (Can be empty)
    offset = offset value
    Return maximum five Tweet objects containing a given hashtag or keyword, sorted in descending order
    For hashtag searches, the word must be mentioned by the tweet in the hashtag_mentions table
    For keyword searches, the keyword must appear in the tweet text
    Output: List of Tweets
    '''
    tweets = []

    try:
        conn = sqlite3.connect(sys.argv[1])
        # Enable foreign key constraints
        conn.execute("PRAGMA foreign_keys = ON;")
        cursor = conn.cursor()

        # Build combined conditions for keywords
        keyword_conditions = " OR ".join(
            [
                f"(LOWER(tweets.text) LIKE ? OR LOWER(tweets.text) LIKE ? OR LOWER(tweets.text) LIKE ?)"
                for _ in keywords
            ]
        )

        # Build combined conditions for hashtags
        hashtag_conditions = " OR ".join(
            [f"LOWER(hashtag_mentions.term) = ?" for _ in hashtags]
        )

        # Combine conditions
        if keywords and hashtags:
            conditions = f"({keyword_conditions}) OR ({hashtag_conditions})"
        elif keywords:
            conditions = f"({keyword_conditions})"
        elif hashtags:
            conditions = f"({hashtag_conditions})"
        else:
            # No keywords or hashtags provided
            return []

        # SQL query to fetch tweets
        query = f"""
            SELECT tweets.tid, tweets.text,
                   tweets.tdate || ' ' || tweets.ttime AS datetime
            FROM tweets
            LEFT JOIN hashtag_mentions ON tweets.tid = hashtag_mentions.tid
            WHERE {conditions}
            GROUP BY tweets.tid
            ORDER BY datetime DESC
            LIMIT 5 OFFSET ?
        """

        # Prepare parameters
        keyword_params = []
        for kw in keywords:
            keyword_params.extend([
                f"{kw} %",  # Start of text
                f"% {kw} %",  # Surrounded by spaces
                f"% {kw}"  # End of text
            ])
        hashtag_params = hashtags
        params = keyword_params + hashtag_params + [offset]

        # Execute the query
        cursor.execute(query, params)
        results = cursor.fetchall()

        # Fetch results as Tweet objects
        for result in results:
            tweet = get_tweet(result[0])
            tweets.append(tweet)

        return tweets

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        raise CustomError(500, "Internal database error")

    finally:
        # Ensure the connection is closed after the operation
        if conn:
            conn.close()


def get_num_replies(tid):
    '''
    Returns the number of replies to a given tweet
    '''
    try:
        # Connect to the database
        conn = sqlite3.connect(sys.argv[1])

        # Enable foreign key constraints
        conn.execute("PRAGMA foreign_keys = ON;")
        
        cursor = conn.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM TWEETS
            WHERE
            replyto_tid = ?
            """, (tid,))
        
        val = cursor.fetchone()
        
        return val[0]
    
    except sqlite3.Error as e:
        print("Database error:", e)
        return 0
    
    finally:
        # Ensure the connection is closed after the operation
        if conn:
            conn.close()

def get_num_retweets(tid):
    '''
    Returns the number of times a given tweet has been retweeted
    '''
    try:
        # Connect to the database
        conn = sqlite3.connect(sys.argv[1])

        # Enable foreign key constraints
        conn.execute("PRAGMA foreign_keys = ON;")
        
        cursor = conn.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM retweets
            WHERE
            tid = ?
            """, (tid,))
        
        val = cursor.fetchone()
        
        return val[0]
    
    except sqlite3.Error as e:
        print("Database error:", e)
        return 0
    
    finally:
        # Ensure the connection is closed after the operation
        if conn:
            conn.close()
