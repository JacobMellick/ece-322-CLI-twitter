from exceptions.custom_exception import CustomError
from models.Tweet import Tweet
from models.User import User
from datetime import datetime
import sqlite3
import sys


def compose(usr, text, reply_to=None):
    '''
    usr = user posting tweet
    text = tweet text
    reply_to = tweet ID of tweet user is responding to (Default is None)
    Output: Confirmation that tweet has been posted (True is fine, can also throw an error)
    '''
    pass


def retweet(usr, tid):
    '''
    usrr = usr id of user retweeting
    tid = tweet id of tweet user is retweeting
    Output: confirmation that tweet has been posted (True is fine, can also throw an error)
    '''
    pass
