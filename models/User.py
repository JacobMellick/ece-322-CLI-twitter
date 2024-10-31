class User():
    def __init__(self, uid, name, num_tweets=0, num_followers=0, num_following=0, recent_tweets=[]):
        self.__uid = uid
        self.__name = name
        self.__num_tweets = num_tweets
        self.__num_followers = num_followers
        self.__num_following = num_following
        self.__recent_tweets = recent_tweets

    def get_name(self):
        '''
        Returns the user's name (not their user id)
        '''
        return self.__name

    def get_id(self):
        '''
        Returns the user's id
        '''
        return self.__uid
