# University Attendance System

A web-based University Attendance Management System built with Django. This system helps universities, lecturers, and students manage attendance records efficiently and securely.

## 📌 Project Overview

The University Attendance System is designed to digitize the traditional attendance process. Lecturers can create attendance sessions, mark student attendance, and view reports, while students can track their attendance records.

The goal of this project is to improve attendance management, reduce paperwork, and provide accurate attendance statistics.

---

## 🚀 Features

### Admin Features

* Manage departments
* Manage courses
* Manage students
* Manage lecturers
* View attendance reports
* Generate attendance statistics

### Lecturer Features

* Login securely
* Create attendance sessions
* Mark student attendance
* View attendance history
* Generate attendance reports

### Student Features

* Login securely
* View attendance records
* Check attendance percentage
* View enrolled courses

---

## 🛠 Technologies Used

* Python
* Django
* HTML5
* CSS3
* Bootstrap
* JavaScript
* SQLite (Development)
* MySQL/PostgreSQL (Production)

---

## 📂 Project Structure

```text
University-Attendance-System/
│
├── attendance/
├── students/
├── lecturers/
├── accounts/
├── templates/
├── static/
├── media/
├── db.sqlite3
├── manage.py
└── README.md
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/University-Attendance-System.git
cd University-Attendance-System
```

### 2. Create a Virtual Environment

```bash
python -m venv myenv
```

### 3. Activate the Virtual Environment

#### Windows

```bash
myenv\Scripts\activate
```

#### Linux/Mac

```bash
source myenv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser

```bash
python manage.py createsuperuser
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

### 8. Open in Browser

```text
http://127.0.0.1:8000/
```

---

## 🔐 User Roles

| Role     | Permissions             |
| -------- | ----------------------- |
| Admin    | Full system control     |
| Lecturer | Manage attendance       |
| Student  | View attendance records |

---

## 📊 Future Improvements

* QR Code Attendance
* Facial Recognition Attendance
* Email Notifications
* Mobile Application
* AI-based Attendance Analytics
* Biometric Integration

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit changes
4. Push to your branch
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Alkama Umar Liman**

* Information Technology Student
* Bayero University Kano (BUK)
* Python & Django Developer

---

## 📧 Contact

For questions, suggestions, or collaborations, feel free to contact me through GitHub.
