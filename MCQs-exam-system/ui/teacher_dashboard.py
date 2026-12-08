import streamlit as st

def show_teacher_dashboard(teacher, exam):
    st.header(teacher.dashboard())
    st.write(f"Welcome, {teacher.username}")
    st.subheader("Current question bank")
    st.write(f"Exam: {exam.title}")
    st.write(f"Available MCQs: {len(exam.questions)}")
    st.write(f"Questions per student: {exam.question_limit}")

    for number, question in enumerate(exam.questions, start=1):
        with st.expander(f"Question {number}: {question.question}"):
            for option in question.options:
                st.write(f"- {option}")
            st.write(f"Correct answer: {question.correct_answer}")
