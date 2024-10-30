class Tweet():
    def __init__(self, writer, writer_name, text, date, num_replies, num_retweets):
        self.__writer = writer
        self.__name = writer_name
        self.__text = text
        self.__date = date
        self.__replies = num_replies
        self.__num_retweets = num_retweets

    def display(self):
        '''
        Format tweet details
        '''
        return ""