class MCQ:
    def __init__(self, question, options, correct_answer):
        if not question.strip():
            raise ValueError("Question cannot be empty")
        if len(options) < 2:
            raise ValueError("At least two options are required")
        if correct_answer not in options:
            raise ValueError("Correct answer must match one of the options")

        self.question = question
        self.options = list(options)
        self.correct_answer = correct_answer
