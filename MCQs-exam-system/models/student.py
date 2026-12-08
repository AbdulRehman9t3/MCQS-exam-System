from models.user import User

class Student(User):
    def __init__(self, user_id, username, password):
        super().__init__(user_id, username, password, "student")
        self.exam_history = []

    def dashboard(self):
        return "Student Dashboard"

    def add_exam_result(self, result):
        self.exam_history.append(result)
