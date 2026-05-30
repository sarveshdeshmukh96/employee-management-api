# Employee Management API

A REST API built using FastAPI, MySQL, SQLAlchemy, JWT Authentication, and Swagger UI.

## Features

* Employee CRUD Operations
* Employee Search
* User Registration
* User Login
* Password Hashing (bcrypt)
* JWT Authentication
* Protected Routes
* Swagger Documentation

## Tech Stack

* FastAPI
* MySQL
* SQLAlchemy
* PyMySQL
* JWT
* bcrypt
* Pydantic

## API Endpoints

### Employee APIs

* GET /employees
* GET /employees/{employee_id}
* GET /employees/search/{name}
* POST /employees
* PUT /employees/{employee_id}
* DELETE /employees/{employee_id}

### User APIs

* POST /users/register
* POST /users/login

## Installation

Install dependencies:

pip install -r requirements.txt

Run the project:

python run.py

Open Swagger:

http://127.0.0.1:8000/docs

## Author

Sarvesh Deshmukh
