class User():
    def __init__(self, uid, name, num_tweets=0, num_followers=0, num_following=0):
        self.__uid = uid
        self.__name = name
        self.__num_tweets = num_tweets
        self.__num_followers = num_followers
        self.__num_following = num_following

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
    
    def display(self):
        '''
        Prints user's information
        '''
        print(f"\nUser ID: {self.__uid}")
        print(f"User name: {self.__name}")
        print(f"Tweets: {self.__num_tweets} | Followers: {self.__num_followers} | Following: {self.__num_following}\n")
    
    def display_short(self):
        '''
        returns user's name and ID
        Not a print so can be used in f string
        '''

        return f"Name: {self.__name} | ID: @{self.__uid}"
