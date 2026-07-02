# Student Management API

A REST API built using Python, Flask, and SQLite for managing student records.

## Features

- Add Student
- Get All Students
- Get Student by ID
- Update Student
- Delete Student

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- SQLite

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /students | Add Student |
| GET | /students | Get All Students |
| GET | /students/<id> | Get Student by ID |
| PUT | /students/<id> | Update Student |
| DELETE | /students/<id> | Delete Student |

## Run the Project

Install dependencies:

pip install -r requirements.txt

Run:

python app.py

Server:

http://127.0.0.1:5000