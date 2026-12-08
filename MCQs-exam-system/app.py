import streamlit as st
from data.demo_data import create_demo_data
from services.auth_service import AuthService
from ui.teacher_dashboard import show_teacher_dashboard
from ui.student_dashboard import show_student_dashboard

st.set_page_config(page_title="MCQ Examination System", page_icon="📝", layout="wide")

if "users" not in st.session_state or "exam" not in st.session_state:
    st.session_state.users, st.session_state.exam = create_demo_data()

if "current_user" not in st.session_state:
    st.session_state.current_user = None

st.title("MCQ Examination System")

if st.session_state.current_user is None:
    st.subheader("Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login", use_container_width=True):
        user = AuthService(st.session_state.users).login(username, password)
        if user:
            st.session_state.current_user = user
            st.rerun()
        else:
            st.error("Invalid username or password")
else:
    user = st.session_state.current_user
    st.sidebar.write(f"Logged in as: {user.username}")
    if st.sidebar.button("Logout"):
        st.session_state.current_user = None
        st.rerun()

    if user.role == "teacher":
        show_teacher_dashboard(user, st.session_state.exam)
    else:
        show_student_dashboard(user, st.session_state.exam)
