class CustomError(Exception):
    def __init__(self, code=400, message="An error occured"):
        self.code = code
        self.message = message
        super().__init__(f"Error {code}: {message}")