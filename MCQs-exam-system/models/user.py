class User:
    def __init__(self, user_id, username, password, role):
        self.__user_id = user_id
        self.__username = username
        self.__password = password
        self.__role = role

    @property
    def user_id(self):
        return self.__user_id

    @property
    def username(self):
        return self.__username

    @property
    def role(self):
        return self.__role

    def verify_password(self, password):
        return self.__password == password

    def dashboard(self):
        raise NotImplementedError
