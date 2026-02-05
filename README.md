A RESTful web application built using Flask, PostgreSQL, JWT Authentication, and Swagger UI for managing library members efficiently.

This project allows administrators to perform secure CRUD operations, authenticate users, and export member data to Excel.

🚀 Features

🔐 JWT-based Authentication (Login System)

📄 Add, Update, Delete Library Members

📋 View All Members

📊 Export Member Data to Excel

📘 Interactive API Documentation with Swagger UI

🗄️ PostgreSQL Database Integration

🛠️ Tech Stack

Backend: Flask (Python)

Database: PostgreSQL

Authentication: Flask-JWT-Extended

API Docs: Flask-RESTX (Swagger UI)

ORM: SQLAlchemy

Data Export: Pandas, OpenPyXL

⚙️ Installation & Setup
git clone https://github.com/your-username/library-member-api.git
cd library-member-api
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py

🌐 API Access

Open in browser:

http://127.0.0.1:5000


Use Swagger UI to test all endpoints.

🔑 Default Login
{
  "username": "admin",
  "password": "admin123"
}

📌 Future Improvements

Web Frontend Integration

Role-Based Access Control

Cloud Deployment

Search & Pagination

Email Notifications
