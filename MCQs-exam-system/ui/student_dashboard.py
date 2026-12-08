import streamlit as st

def show_student_dashboard(student, exam):
    st.header(student.dashboard())
    st.write(f"Welcome, {student.username}")
    questions = exam.get_questions()

    if "submitted_result" not in st.session_state:
        st.session_state.submitted_result = None

    if st.session_state.submitted_result is None:
        st.subheader(exam.title)
        with st.form("student_exam_form"):
            answers = {}
            for index, question in enumerate(questions):
                st.write(f"**{index + 1}. {question.question}**")
                answers[str(index)] = st.radio(
                    "Select your answer",
                    question.options,
                    key=f"answer_{index}",
                    index=None
                )
            submitted = st.form_submit_button("Submit Exam")

        if submitted:
            result = exam.calculate_result(answers)
            student.add_exam_result(result)
            st.session_state.submitted_result = result
            st.rerun()
    else:
        result = st.session_state.submitted_result
        st.success("Exam submitted successfully")
        st.metric("Score", f"{result['score']} / {result['total']}")
        st.metric("Percentage", f"{result['percentage']}%")
        if st.button("Retake Demo Exam"):
            st.session_state.submitted_result = None
            st.rerun()
