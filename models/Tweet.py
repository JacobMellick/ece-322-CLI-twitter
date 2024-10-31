class Tweet():
    def __init__(self, tid, writer, writer_name, text, date, num_replies, num_retweets):
        self.__tid = tid                  # The id of the tweet
        self.__writer = writer            # The UID of the tweet's author
        self.__name = writer_name         # The display name of the tweet's author
        self.__text = text                # The main content of the tweet
        self.__date = date                # The date and time when the tweet was created
        self.__num_replies = num_replies      # The count of replies to this tweet
        # The count of retweets this tweet has received
        self.__num_retweets = num_retweets

    def display_long(self):
        '''
        Display the formatted tweet
        '''
        print()
        print(self.__name)
        print(self.__date)
        print()
        print(self.__text)
        print("Replies: " + str(self.__num_replies) +
              " | Retweets: " + str(self.__num_retweets) + "\n")
