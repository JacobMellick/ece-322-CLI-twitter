class User():
    def __init__(self, uid, name):
        self.uid = uid
        self.name = name
        self.num_tweets = 0
        self.num_followers = 0
        self.num_followed = 0
        self.recent_tweets = []

    def get_name(self):
        return self.__name
