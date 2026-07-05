# 🎓 InternHub

InternHub is a web-based internship management platform developed with **Django**. It connects students and companies by providing a simple and efficient environment where companies can publish internship opportunities and students can easily search and apply for them.

The project was developed as an academic project to learn Django, the MVT architecture, CRUD operations, authentication, and relational databases.

---

## 🚀 Features

### 👨‍🎓 Student
- Create an account
- Login & Logout
- Browse internship offers
- Search internships
- Apply for internships
- Upload CV
- View application history
- Edit profile
- Receive notifications
- Submit feedback

### 🏢 Company
- Create an account
- Login & Logout
- Manage company profile
- Publish internship offers
- Edit internship offers
- Delete internship offers
- View applications
- Accept or reject candidates
- Upload company logo
- Receive notifications

---

## 🛠️ Technologies Used

### Backend
- Django
- Python

### Frontend
- HTML5
- CSS3
- Bootstrap

### Database
- SQLite3

### Architecture
- Django MVT (Model - View - Template)

---

## 📂 Project Structure

```
InternHub/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── stages/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   ├── admin.py
│   └── migrations/
│
├── templates/
│   ├── stagiaire/
│   ├── societe/
│   ├── stages/
│   ├── base.html
│   └── home.html
│
├── media/
│   ├── cv/
│   └── logos/
│
├── db.sqlite3
├── manage.py
└── requirements.txt
```

---

## 📋 Main Functionalities

- User Authentication
- Internship Management (CRUD)
- Company Management
- Student Management
- Internship Applications
- Notifications
- Feedback System
- CV Upload
- Company Logo Upload
- Profile Management

---

## 🏗️ Architecture

The project follows Django's **MVT (Model-View-Template)** architecture.

- **Model** → Database models
- **View** → Business logic
- **Template** → User interface

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/internhub.git
cd internhub
```

### 2. Create a virtual environment

Windows

```bash
python -m venv env
env\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv env
source env/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply migrations

```bash
python manage.py migrate
```

### 5. Create a superuser (optional)

```bash
python manage.py createsuperuser
```

### 6. Run the server

```bash
python manage.py runserver
```

Open your browser and visit:

```
http://127.0.0.1:8000/
```

---

## 📸 Screenshots

You can add screenshots here.

Example:

```
screenshots/
│
├── home.png
├── login.png
├── student-dashboard.png
├── company-dashboard.png
└── internship-list.png
```

---

## 🎯 Learning Objectives

This project helped us to:

- Learn Django Framework
- Understand the MVT architecture
- Build CRUD applications
- Work with relational databases
- Implement authentication
- Handle file uploads
- Develop responsive web interfaces
- Manage relationships between database models

---

## 🔮 Future Improvements

- Advanced search and filtering
- Real-time messaging
- Online deployment
- Email notifications
- Dashboard analytics
- Internship recommendations
- REST API
- Docker support
- PostgreSQL integration

---

## 👩‍💻 Authors

- **Yossr Ammar**
- **Fatma Ezzahre Stambouli**

---

## 📚 References

- Django Documentation
- Bootstrap Documentation
- Python Documentation

---

## 📄 License

This project was developed for educational purposes.
