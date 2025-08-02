🔐 Role-Based User Auth App — Features & Functionalities
This application is a secure Flask-based web app with full-stack capabilities for user registration, authentication, profile management, and dashboard viewing. It uses JWT (JSON Web Tokens) for secure authentication and MySQL as the backend database.

✅ Features
1. 🏠 Home Page
Welcome screen with navigation options.

Redirects to Register and Login pages.

2. 🔐 User Registration
Register with username, password, confirm password, and role (e.g., admin/user).

Password hashing using werkzeug.security.

Redirects to login after successful registration.

Validation: Password match check and existing username check.

3. 🔑 User Login
Authenticate users with username and password.

On success, generates a JWT token.

Protected routes require this token in the Authorization header (Bearer <token> format).

4. 🎛️ Post-Login User Dashboard
After login, user is redirected to a page with three options:

➕ Enter Records

📊 View Dashboard

🚪 Logout

5. 📝 Enter Records (User Info Form)
Submit and update profile details:

Name, Age, Mobile, Email, City

Stored in the users table using parameterized SQL queries.

Only accessible via valid JWT.

6. 📄 View Dashboard
Displays the logged-in user's saved profile information.

Protected by JWT authentication.

7. 🚪 Logout
Client-side logout handled by removing the token (no token blacklist).

Optionally redirect to login page.

8. 🔐 Token-Protected Routes
Decorator @token_required ensures protected endpoints can only be accessed with a valid JWT token.

All personal and dashboard routes are secured.

9. 🧩 REST API + Swagger Docs (Optional)
Swagger UI available at /swagger (if enabled in main app).

Helps test APIs visually with token injection.

10. 💅 Responsive & Styled HTML Templates
Jinja2 templates styled with embedded CSS:

home.html

register.html

login.html

user_options.html

user_info.html

dashboard.html

⚙️ Technologies Used
Layer	Stack
Backend	Flask, Python
Frontend	HTML, CSS (Jinja2 templating)
Database	MySQL (via MySQLdb connector)
Auth	JWT (JSON Web Tokens)
Security	Hashed passwords with Werkzeug
Docs (Optional)	Swagger UI via flask_swagger_ui

📁 Folder Structure (Sample)
role_auth_app/
│
├── templates/
│   ├── home.html
│   ├── register.html
│   ├── login.html
│   ├── user_info.html
│   ├── dashboard.html
│   └── user_options.html
│
├── static/
│   └── style.css
│
├── routes/
│   ├── auth_routes.py
│   └── profile_routes.py
│
├── models.py
├── config.py
├── app.py
└── requirements.txt
