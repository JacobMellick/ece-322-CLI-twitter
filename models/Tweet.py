class Tweet():
    def __init__(self, tid, writer_id, writer_name, text, date, num_replies=0, num_retweets=0, is_retweet=False, retweeter_id=None, retweeter_name=None, retweet_date=None):
        self.__tid = tid                  # The id of the tweet
        self.__writer_id = writer_id            # The UID of the tweet's author
        self.__writer_name = writer_name         # The display name of the tweet's author
        self.__text = text                # The main content of the tweet
        self.__date = date                # The date and time when the tweet was created
        self.__num_replies = num_replies      # The count of replies to this tweet
        # The count of retweets this tweet has received
        self.__num_retweets = num_retweets
        self.__is_retweet = is_retweet
        self.__retweeter_id=retweeter_id
        self.__retweeter_name=retweeter_name
        self.__retweet_date=retweet_date

    def get_id(self):
        return self.__tid
    
    def get_writer_id(self):
        return self.__writer_id
    
    def display_long(self):
        '''
        Display the formatted tweet with stats
        '''
        
        print("\n------")
        print(f"{self.__writer_name} (@{self.__writer_id})")
        print(f"Posted: {self.__date}")
        print()
        print(self.__text)
        print("Replies: " + str(self.__num_replies) +
              " | Retweets: " + str(self.__num_retweets))
        print("------\n")

    
    def display_short(self):
        '''
        Display the formatted tweet with minimal stats
        '''
        print("\n------")
        if self.__is_retweet:
            print(f"{self.__retweeter_name} (@{self.__retweeter_id}) retweeted on {self.__retweet_date}:\n")
        print(f"{self.__writer_name} | @{self.__writer_id}")
        print(f"Posted: {self.__date}")
        print()
        print(self.__text)
        print("------\n")

