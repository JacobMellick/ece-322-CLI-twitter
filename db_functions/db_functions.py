from exceptions.custom_exception import CustomError
from models.Tweet import Tweet
from datetime import datetime
import sqlite3


def get_user(usr, pwd):
    '''
    usr = usr in users table
    pwd = pwd in users table
    Verifies that user exists in database and password is correct
    If usr is not in db raise CustomError(404, "User not found")
    If password is not correct raise CustomError(401, "Incorrect password")
    Return User object
    '''
    pass


def get_user_detailed(uid):
    '''
    uid = user id

    '''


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
    pass


def get_tweet(tweet_id):
    '''
    tweet_id = tid in tweets table
    Note: Use datetime
    Output: Tweet object containing: 
    1. tweet writer's id (writer): str
    2. tweet writer's name (name): str
    3. tweet text (text): str
    4. tweet date (tdate): datetime
    5. number of replies to the tweet (num_replies): int
    6. number of times the tweet has been retweeted (num_retweets): int
    '''
    pass


def get_recent_tweets(usr, offset):
    '''
    usr = user id of tweet writer
    Note: use datetime
    Output: List of user's three most recent tweets (Tweet objects)
    '''
    pass


def get_followers(usr):
    '''
    usr = user id of user we want to get followers for
    Output: List of User objects
    '''


def get_home_tweets(usr, offset):
    '''
    usr = usr from users table
    offset = offset value (If offset is 0, return top five most recent, if offset is 1, return the 6th to 10th most recent,
    if offset is 2, return the 11th to 15th most recent, etc)
    Return maximum five tweet ids, sorted in descending order
    Tweets should either be tweets posted by users usr follows or retweets by users usr follows
    '''
    pass


def search_tweets(hashtags, keywords, offset):
    '''
    hashtags = list of hashtags to search (Can be empty)
    keywords = list of keywords to search (Can be empty)
    offset = offset value (If offset is 0, return top five most recent, if offset is 1, return the 6th to 10th most recent,
    if offset is 2, return the 11th to 15th most recent, etc)
    Return maximum five Tweet objects containing a given hashtag or keyword, sorted in descending order
    For hashtag searches, the word must be mentioned by the tweet in the hashtag_mentions table
    For keyword searches, the keyword must appear in the tweet text
    Output: List of tweet ids
    '''
    pass


def search_users(keyword, offset):
    '''
    keyword = search term
    offset = offset value (If offset is 0, return top five users with shortest names,
    if offset is 1, return 6-10, etc)
    Return maximum five Users
    '''
    pass


def retweet(user, Tweet):
    '''

    '''
