from exceptions.custom_exception import CustomError
from models.Tweet import Tweet
from models.User import User
from datetime import datetime
import sqlite3
import sys


def auth_user(usr, pwd):
    '''
    usr = usr in users table
    pwd = pwd in users table
    Verifies that user exists in database and password is correct
    If usr is not in db raise CustomError(404, "User not found")
    If password is not correct raise CustomError(401, "Incorrect password")
    Return User object containing name and uid
    '''
    # Connect to the database
    try:
        conn = sqlite3.connect(sys.argv[1])

        # Enable foreign key constraints
        conn.execute("PRAGMA foreign_keys = ON;")

        cursor = conn.cursor()

        # Query to find user by username
        cursor.execute(
            "SELECT usr, name, email, phone, pwd FROM users WHERE usr = ?", (usr,))
        result = cursor.fetchone()

        # If no user is found, raise an error
        if result is None:
            raise CustomError(404, "User not found")

        # Extract user details from the query result
        usr, name, email, phone, stored_pwd = result

        # Check if the provided password matches
        if stored_pwd != pwd:
            raise CustomError(401, "Incorrect password")

        # Create and return a User object
        user = User(usr, name)
        return user

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        raise CustomError(500, "Internal database error")

    finally:
        # Ensure the connection is closed after the operation
        if conn:
            conn.close()


def get_user(uid):
    '''
    uid = user id we want to get information for
    This function returns a complete representation of the user as per the schema in models/User.py
    Output: A complete User object containing:
    - uid: the user's ID
    - name: the user's name
    - num_tweets: the number of tweets the user has made
    - num_followers: the number of users the user is followed by
    - num_following: the number of users the user follows
    '''
    try:
        # Connect to the database
        conn = sqlite3.connect(sys.argv[1])

        # Enable foreign key constraints
        conn.execute("PRAGMA foreign_keys = ON;")

        cursor = conn.cursor()

        cursor.execute("""
                    SELECT
                       name
                       FROM users
                       WHERE usr = ?""", (uid,))
        
        name = cursor.fetchone()[0]

        # Get additional details using helper functions
        num_tweets = get_num_tweets(uid)
        num_followers = get_num_followers(uid)
        num_following = get_num_following(uid)

        # Create and return a User object
        user = User(
            uid=uid,
            name=name,
            num_tweets=num_tweets,
            num_followers=num_followers,
            num_following=num_following,
        )
        return user

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        raise CustomError(500, "Internal database error")

    finally:
        # Ensure the connection is closed after the operation
        if conn:
            conn.close()


def create_user(name, email, phone, pwd):
    '''
    name = User's name
    email = User's email
    phone = User's phone number
    pwd = User's password
    Insert user into db and get user ID
    If insert is successful, return User object
    If not, raise CustomError(400, "Unable to create user")
    '''
    try:
        # Connect to the database
        conn = sqlite3.connect(sys.argv[1])

        # Enable foreign key constraints
        conn.execute("PRAGMA foreign_keys = ON;")

        cursor = conn.cursor()

        # Generate user ID
        cursor.execute("SELECT MAX(usr) FROM users")
        user_id = cursor.fetchone()[0]

        if user_id is None:
            user_id = 1
        else:
            user_id += 1

        # Insert user into the database
        cursor.execute(
            "INSERT INTO users (usr, name, email, phone, pwd) VALUES (?, ?, ?, ?, ?)",
            (user_id, name, email, phone, pwd)
        )

        # Commit the transaction
        conn.commit()

        # Verify if the insertion was successful
        cursor.execute("SELECT usr FROM users WHERE usr = ?", (user_id,))
        if cursor.fetchone() is None:
            raise CustomError(400, "Unable to create user")

        # Return a User object
        user = User(user_id, name)
        return user

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        raise CustomError(500, "Internal database error")

    finally:
        # Ensure the connection is closed after the operation
        if conn:
            conn.close()

def get_followers(usr):
    '''
    usr = user id of user we want to get followers for
    Output: List of User objects
    '''
    followers = []
    try:
        # Connect to the database
        conn = sqlite3.connect(sys.argv[1])

        # Enable foreign key constraints
        conn.execute("PRAGMA foreign_keys = ON;")

        cursor = conn.cursor()

        cursor.execute("""
                    SELECT 
                     flwer 
                     FROM follows
                     WHERE flwee = ?
                    """, (usr,))
        
        follower_ids = cursor.fetchall()

        for follower_id in follower_ids:
            followers.append(get_user(follower_id[0]))
        
        return followers

    except sqlite3.Error as e:
        print(f"Database error: {e}")
    
    finally:
        # Ensure the connection is closed after the operation
        if conn:
            conn.close()
            

def get_paginated_followers(usr, offset=0, limit=5):
    '''
    usr = user id of the user we want to get followers for
    offset = the starting point for followers to retrieve (default is 0)
    limit = the number of followers to retrieve at a time (default is 5)
    Output: List of User objects
    '''
    # Get all followers
    all_followers = get_followers(usr)

    # Slice the list to get only the followers within the current offset and limit
    paginated_followers = all_followers[offset:offset + limit]

    return paginated_followers


def get_num_tweets(usr):
    '''
    usr = usr we want number of tweets for
    Return the number of tweets usr has posted
    Output: int
    '''
    try:
        # Connect to the database
        conn = sqlite3.connect(sys.argv[1])

        # Enable foreign key constraints
        conn.execute("PRAGMA foreign_keys = ON;")

        cursor = conn.cursor()

        cursor.execute("""
                    SELECT 
                     COUNT(*) 
                     FROM tweets
                     WHERE writer_id = ?
                    """, (usr,))
        
        num_tweets = cursor.fetchone()

        return num_tweets[0]
    
    except sqlite3.Error as e:
        print(f"Database error: {e}")

    finally:
        # Ensure the connection is closed after the operation
        if conn:
            conn.close()

def get_num_followers(usr):
    '''
    usr = user id of user we want to get the number of followers of
    Output: int (count of user followers)
    '''

    try:
        # Connect to the database
        conn = sqlite3.connect(sys.argv[1])

        # Enable foreign key constraints
        conn.execute("PRAGMA foreign_keys = ON;")

        cursor = conn.cursor()

        cursor.execute("""
                    SELECT 
                     COUNT(*) 
                     FROM follows
                     WHERE flwee = ?
                    """, (usr,))
        
        num_followers = cursor.fetchone()

        return num_followers[0]
    except sqlite3.Error as e:
        print(f"Database error: {e}")
    
    finally:
        # Ensure the connection is closed after the operation
        if conn:
            conn.close()

    


def get_num_following(usr):
    '''
    usr = user id of the user we want to get the number of followings of
    Get the number of users the given user follows
    Output: int (count of followed accounts)
    '''

    try:
        # Connect to the database
        conn = sqlite3.connect(sys.argv[1])

        # Enable foreign key constraints
        conn.execute("PRAGMA foreign_keys = ON;")

        cursor = conn.cursor()

        cursor.execute("""
                    SELECT 
                     COUNT(*) 
                     FROM follows
                     WHERE flwer = ?
                    """, (usr,))
        
        num_following = cursor.fetchone()

        return num_following[0]
    
    except sqlite3.Error as e:
        print(f"Database error: {e}")
    
    finally:
        # Ensure the connection is closed after the operation
        if conn:
            conn.close()


def search_users(keyword, offset):
    '''
    keyword = search term
    offset = offset value
    Output: List of User objects
    Return maximum five Users
    '''
    users = []
    try:
        conn = sqlite3.connect(sys.argv[1])
        conn.execute("PRAGMA foreign_keys = ON;")
        cursor = conn.cursor()
        keyword = f"%{keyword}%"

        cursor.execute("""
                       SELECT usr, name 
                       FROM users 
                       WHERE name LIKE ? 
                       ORDER BY LENGTH(name) ASC 
                       LIMIT 5 OFFSET ?""", (keyword, offset))
        results = cursor.fetchall()

        for result in results:
            users.append(User(result[0], result[1]))


        return users
    
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return []
    
    finally:
        if conn:
            conn.close()


def follow_user(uid, follow_id):
    '''
    uid = user who wants to follow
    follow_id = user who the prev user wants to follow
    Update the DB so the user who uid belongs to follows the user follow_id belongs to
    Raise a CustomError if the user is already following the target user.
    '''
    try:
        # Connect to the database
        conn = sqlite3.connect(sys.argv[1])

        # Enable foreign key constraints
        conn.execute("PRAGMA foreign_keys = ON;")

        cursor = conn.cursor()

        # Check if the follow relationship already exists
        cursor.execute("SELECT 1 FROM follows WHERE flwer = ? AND flwee = ?", (uid, follow_id))
        if cursor.fetchone() is not None:
            # If a record is found, raise an error
            raise CustomError(400, "User is already following the target user")

        # Insert the new follow relationship
        cursor.execute("INSERT INTO follows (flwer, flwee, start_date) VALUES (?, ?, ?)", 
                       (uid, follow_id, datetime.now().date()))

        # Commit the transaction
        conn.commit()
        print("Follow successful.")
        
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        raise CustomError(500, "Internal database error")  # Raise custom error for other DB issues
    
    finally:
        # Ensure the connection is closed after the operation
        if conn:
            conn.close()

    
