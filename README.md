# vit-student-hub
Name: Amishi
Task: Task 2 - Build a Useful VIT-Centric Project

Project Summary
VIT Student Hub is a simple backend prototype developed using Python and Flask.

The project aims to bring together commonly used student resources in one place. The current version provides sample endpoints for academic resources, campus events, and a lost-and-found section.

This project is intended as an initial prototype and demonstrates how student-related information can be organized and accessed through web routes.

Problem Statement
Students often rely on multiple sources for finding study materials, learning about events, or checking lost-and-found updates.

The goal of this project is to provide a central platform that can be expanded into a useful student utility for the VIT community.

Intended Users
VIT students
Freshers looking for academic resources
Students interested in campus events
Students using lost-and-found services
Technology Stack
Python
Flask
Features Implemented
1. Academic Resources
Provides sample academic resources through an API endpoint.

Route:

/resources
2. Event Discovery
Provides sample campus event information.

Route:

/events
3. Lost and Found
Provides sample lost-and-found entries.

Route:

/lost-found
4. Home Route
Displays project information and available features.

Route:

/
Setup Instructions
Install Dependencies
pip install -r requirements.txt
Run the Application
python app.py
Open in Browser
http://127.0.0.1:5000
Verification Steps
Run the Flask application.
Visit:
http://127.0.0.1:5000
Test the following routes:
http://127.0.0.1:5000/resources
http://127.0.0.1:5000/events
http://127.0.0.1:5000/lost-found
Verify that JSON data is returned successfully.
Sample Data
The current version uses sample/mock data for:

Academic resources
Campus events
Lost-and-found records
No real student data is used.

Current Limitations
No database integration
Data is not stored permanently
No authentication system
No frontend interface
Sample data only
Future Improvements
Database support using SQLite
User authentication
Resource uploads
Event registration
Search functionality
Frontend dashboard
Source Credits
Flask Documentation
Python Documentation
No third-party datasets or private information were used.
