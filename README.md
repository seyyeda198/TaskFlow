# TaskFlow – To-Do Management System

## Project Overview

TaskFlow is a simple To-Do Management System developed using Django. It helps users organize their daily tasks through a clean and user-friendly interface.

This project is being developed step by step to understand Django's MVT architecture, forms, validation, templates, and Git workflow.

## Features

- Homepage with navigation.
- Add Task form.
- HTML form handling using POST method.
- Django Forms for form handling.
- Server-side form validation.
- Custom validation for task title and description.
- Redirect to a separate success page after valid submission.
- Professional UI using CSS.

## Technologies Used

- Python
- Django
- HTML
- CSS
- Git
- GitHub

## Project Structure

```text
TaskFlow/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── tasks/
│   ├── templates/
│   │   └── tasks/
│   │       ├── home.html
│   │       ├── add_task.html
│   │       └── success.html
│   │
│   ├── static/
│   │   └── tasks/
│   │       └── css/
│   │           └── style.css
│   │
│   ├── forms.py
│   ├── urls.py
│   └── views.py
│
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/seyyeda198/TaskFlow.git
```

2. Move into the project folder:

```bash
cd TaskFlow
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the development server:

```bash
python manage.py runserver
```

7. Open the application in your browser:

```text
http://127.0.0.1:8000/
```

## Current Project Scope

This version focuses on Django MVT architecture, templates, forms, and validation.

Task data is not stored permanently because database models have not yet been implemented.

## Future Improvements

- Django Models and database integration.
- Create, Read, Update, and Delete (CRUD) operations.
- User authentication.
- Task management features.