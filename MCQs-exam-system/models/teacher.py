from models.user import User

class Teacher(User):
    def __init__(self, user_id, username, password):
        super().__init__(user_id, username, password, "teacher")
        self.question_banks = []

    def dashboard(self):
        return "Teacher Dashboard"

    def add_question_bank(self, question_bank):
        self.question_banks.append(question_bank)
