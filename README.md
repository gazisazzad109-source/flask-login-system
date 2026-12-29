# Flask User Authentication & Login System

A lightweight, secure, and beginner-friendly authentication system built with Python and Flask. This project implements essential user management workflows, including secure password hashing, user registration, login/logout handling, and server-side session management.

---

## ✨ Features

- **User Registration:** Allows new users to create an account with validation checks to prevent duplicate usernames or emails.
- **User Login & Logout:** Authenticates registered users and cleanly clears session data upon logout.
- **Password Hashing:** Protects user credentials by hashing passwords before storing them in the database (using `werkzeug.security` / `bcrypt`), ensuring plain-text passwords are never saved.
- **Session Management:** Uses Flask's secure cookie-based sessions to keep users logged in across requests and restrict access to protected routes.
- **Route Protection:** Decorators/checks to ensure unauthorized users are redirected to the login page when attempting to access private dashboards.

---

## 🛠️ Tech Stack

- **Backend:** Python 3.x, Flask
- **Security:** Werkzeug Security (`generate_password_hash`, `check_password_hash`), Flask Sessions
- **Database:** SQLite / SQLAlchemy *(update this if you used a different database)*
- **Frontend:** HTML5, CSS3, Jinja2 Templates

---

## 📁 Project Structure

```text
flask-login-system/
├── app.py                  # Main Flask application and routes
├── requirements.txt        # Project dependencies
├── instance/
│   └── database.db         # SQLite database file (auto-generated)
└── templates/
    ├── base.html           # Base layout template
    ├── login.html          # Login form page
    ├── register.html       # Registration form page
    └── dashboard.html      # Protected user dashboard
```

---

## 🚀 Getting Started

Follow these steps to set up and run the project locally on your machine.

### 1. Clone the Repository
```bash
git clone https://github.com
cd flask-login-system
```

### 2. Create a Virtual Environment (Recommended)
```bash
# Linux/macOS
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install flask
```
*(If you have a `requirements.txt` file, run `pip install -r requirements.txt` instead.)*

### 4. Configure Environment Variables
Create a `.env` file or set a secret key in `app.py` to secure user sessions:
```env
SECRET_KEY=your_super_secret_random_key
```

### 5. Run the Application
```bash
python app.py
```
Once the server starts, open your browser and navigate to:
👉 `http://127.0.0.1:5000`

---

## 🔒 Security Best Practices Used

- **Never store plain-text passwords:** All passwords are salted and hashed before database insertion.
- **Session Secret Key:** Sessions are cryptographically signed using `app.secret_key` to prevent cookie tampering.
- **Parameterized Queries:** Database queries use ORM/parameter binding to prevent SQL injection attacks.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to fork this repository and submit a pull request.

Practicing open-source Pull Request workflow.
