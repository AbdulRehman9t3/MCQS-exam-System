# MCQ Examination System

A Python OOP and Streamlit project foundation for a web-based MCQ examination system.

## Folder structure

```text
mcq_examination_system/
├── app.py
├── requirements.txt
├── README.md
├── models/
│   ├── __init__.py
│   ├── user.py
│   ├── teacher.py
│   ├── student.py
│   ├── mcq.py
│   └── exam.py
├── services/
│   ├── __init__.py
│   └── auth_service.py
├── data/
│   ├── __init__.py
│   └── demo_data.py
└── ui/
    ├── __init__.py
    ├── teacher_dashboard.py
    └── student_dashboard.py
```

## Setup

```bash
python -m venv venv
```

Windows:

```bash
venv\\Scripts\\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run:

```bash
streamlit run app.py
```

## Demo login

| Role | Username | Password |
|---|---|---|
| Teacher | teacher | teacher123 |
| Student | student | student123 |

This is the Week 1 foundation. PDF, DOCX and TXT uploading, MCQ extraction, database storage, random question selection, and exam timer are planned for later weeks.
