Employee Management System
Machine Test Project

This project is developed as part of a Machine Test to build an Employee Management System using Django and Django REST Framework.

The system allows users to authenticate, design dynamic forms for employee details, create employees using those forms, and manage employee records.

Features
Authentication & Profile Management

The application supports complete user authentication.

Register

Users can create a new account.

Login

Users can log in and receive JWT Access and Refresh Tokens for authentication.

Change Password

Authenticated users can change their password.

Profile

Users can view and update their profile details.

Employee Management
Dynamic Form Builder

The system allows users to create dynamic forms.

Features include:

Add new fields dynamically

Select field types such as:

Text

Number

Date

Password

Rearrange fields using Drag and Drop

Store dynamic form structure in the database

Employee Creation

Employees can be created using the dynamic form fields.

Features:

Form fields are generated dynamically

Employee details are submitted using AJAX / Fetch API

Data is stored in the database

Employee Listing

Displays a list of all employees.

Features:

View all employee records

Display values based on dynamic fields

Search employees using field values

Delete employee records

API Development

All functionalities are also implemented using REST APIs.

Authentication APIs :--
      API	                    Method	        Description
/api/accounts/register/	        POST	        Register user
/api/accounts/login/	        POST	        Login user
/api/accounts/change-password/	POST	        Change password
/api/accounts/profile/	GET /   PUT	            View or update profile

Dynamic Form APIs:--

API	                    Method	Description
/employee/create-field/	POST	Create dynamic field
/employee/fields/	    GET	    Get dynamic fields

Employee APIs:--
API	                       Method	Description
/employee/create-employee/	POST	Create employee
/employee/employee-list/	GET	    List employees
/employee/delete/<id>/	    DELETE	Delete employee
Technology Stack

Backend

Python

Django

Django REST Framework

JWT Authentication

Frontend

HTML

CSS

JavaScript

AJAX / Fetch API

Database

SQLite

Version Control

Git


Project Structure
employee_management_system
│
├── accounts
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── employee
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── templates
│   ├── login.html
│   ├── register.html
│   ├── profile.html
│   ├── form_builder.html
│   ├── employee_create.html
│   └── employee_list.html
│
├── static
│   ├── css
│   └── js
│
├── manage.py
└── README.md
Installation
Clone Repository
git clone https://github.com/yourusername/employee-management-system.git
Navigate to Project
cd employee-management-system
Create Virtual Environment
python -m venv env

Activate environment

env\Scripts\activate
Install Dependencies
pip install -r requirements.txt
Run Migrations
python manage.py makemigrations
python manage.py migrate
Run Development Server
python manage.py runserver
Access Application

Open in browser:

http://127.0.0.1:8000/login/
http://127.0.0.1:8000/register/
http://127.0.0.1:8000/profile/
http://127.0.0.1:8000/employee/form-builder/
http://127.0.0.1:8000/employee/create-employee/
http://127.0.0.1:8000/employee/employee-list/