# Secure Login System

A simple and secure login web application built using **Flask**, **SQLite**, and **bcrypt**. This project demonstrates the basic concepts of user authentication, password security, session management, and protection against common security vulnerabilities.

---

## 🚀 Features

- User Registration
- User Login
- Secure Password Hashing using **bcrypt**
- Input Validation
- SQL Injection Protection using Parameterized Queries
- Session Management
- Logout Functionality

---

## 🛠️ Technologies Used

- Python
- Flask
- SQLite
- bcrypt
- HTML
- CSS

---

## 📂 Project Structure

```
secure-login-system/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── users.db
├── .gitignore
│
├── templates/
│   ├── home.html
│   ├── login.html
│   └── register.html
│
└── static/
    └── style.css
```

---

## 📥 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/AslamMd-17/secure-login-system.git
```

### 2. Navigate to the Project

```bash
cd secure-login-system
```

### 3. Create a Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 🔐 Security Features

- Passwords are securely hashed using **bcrypt** before being stored in the database.
- User input is validated before processing.
- SQL Injection attacks are prevented using parameterized SQLite queries.
- Flask sessions are used to manage logged-in users securely.
- Users can log out to terminate their session.

---

## 📋 Usage

### Register

- Create a new account using a unique username and a password with at least 8 characters.

### Login

- Log in using your registered username and password.

### Home

- After successful login, users are redirected to the home page.

### Logout

- Click the **Logout** button to securely end your session.

---

## 📦 Requirements

- Python 3.x
- Flask
- bcrypt

Install all required packages using:

```bash
pip install -r requirements.txt
```

---

## 📖 Learning Outcomes

This project demonstrates:

- User Authentication
- Password Hashing
- Session Management
- SQLite Database Operations
- SQL Injection Prevention
- Basic Web Security Best Practices

---

## 📄 License

This project was developed for educational and internship purposes.

---

## 👨‍💻 Author

**Mohammad Aslam**