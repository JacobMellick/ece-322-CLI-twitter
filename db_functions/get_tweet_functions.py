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
    pass


def get_recent_tweets(usr, offset):
    '''
    usr = user id of tweet writer
    Note: use datetime
    Output: List of user's three most recent tweets (Tweet objects)
    '''
    pass


def get_home_tweets(usr, offset):
    '''
    usr = usr from users table
    offset = offset value (If offset is 0, return top five most recent, if offset is 1, return the 6th to 10th most recent,
    if offset is 2, return the 11th to 15th most recent, etc)
    Return maximum five Tweet objects (can use get_tweet to get tweet info from tweet ids), sorted in descending order
    Tweets should either be tweets posted by users usr follows or retweets by users usr follows
    Output: List of Tweet objects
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
    Output: List of Tweets
    '''
    pass


def get_num_tweets(usr):
    '''
    usr = usr we want number of tweets for
    Return the number of tweets usr has posted
    Output: int
    '''
    pass
