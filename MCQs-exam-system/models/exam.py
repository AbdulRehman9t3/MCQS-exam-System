class Exam:
    def __init__(self, title, questions=None, duration=30, question_limit=10):
        self.title = title
        self.questions = list(questions) if questions else []
        self.duration = duration
        self.question_limit = question_limit

    def add_question(self, mcq):
        self.questions.append(mcq)

    def get_questions(self):
        return self.questions[:self.question_limit]

    def calculate_result(self, answers):
        score = sum(
            1 for index, question in enumerate(self.get_questions())
            if answers.get(str(index)) == question.correct_answer
        )
        total = len(self.get_questions())
        percentage = (score / total * 100) if total else 0
        return {"score": score, "total": total, "percentage": round(percentage, 2)}
