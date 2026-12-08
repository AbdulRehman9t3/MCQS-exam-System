class AuthService:
    def __init__(self, users):
        self.users = users

    def login(self, username, password):
        for user in self.users:
            if user.username == username and user.verify_password(password):
                return user
        return None
