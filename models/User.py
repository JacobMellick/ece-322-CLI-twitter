class User():
    def __init__(self, uid, name):
        self.__uid = uid
        self.__name = name
    
    def get_uid(self):
        return self.__uid
    
    def get_name(self):
        return self.__name
        