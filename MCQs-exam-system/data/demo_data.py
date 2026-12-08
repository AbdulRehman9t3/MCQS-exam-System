from models.teacher import Teacher
from models.student import Student
from models.mcq import MCQ
from models.exam import Exam

def create_demo_data():
    teacher = Teacher(1, "teacher", "teacher123")
    student = Student(2, "student", "student123")

    questions = [
        MCQ("What does OOP stand for?", ["Object Oriented Programming", "Open Output Program", "Object Order Process", "Only One Program"], "Object Oriented Programming"),
        MCQ("Which method is called automatically when an object is created?", ["start()", "__init__()", "main()", "create()"], "__init__()"),
        MCQ("Which OOP concept allows a class to use properties of another class?", ["Encapsulation", "Inheritance", "Polymorphism", "Abstraction"], "Inheritance")
    ]

    exam = Exam("OOP Practice Exam", questions, duration=30, question_limit=3)
    teacher.add_question_bank(exam)
    return [teacher, student], exam
