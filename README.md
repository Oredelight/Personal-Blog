# Personal Blog 

A simple personal blog application built with Flask that allows visitors to read published articles and provides an admin-only dashboard to manage content.

Articles are stored on the filesystem using JSON files, making the project lightweight and easy to understand.

---

## Features

### Guest Section
- Home page displaying a list of published articles
- Article page displaying full article content and publication date

### Admin Section
- Admin login with session-based authentication
- Dashboard to view all articles
- Add new articles
- Edit existing articles
- Delete articles

---

## Tech Stack

- Python
- Flask
- HTML
- CSS
- Jinja2

---

## Project Structure

├── app.py\
├── utils.py\
├── articles/\
│ └── *.json\
├── static/\
│ └── style.css\
├── templates/\
│ ├── home.html\
│ ├── article.html\
│ ├── auth/\
│ │ └── login.html\
│ └── admin/\
│ ├── dashboard.html\
│ ├── new.html\
│ └── edit.html\
└── README.md


---

## Admin Access

Admin authentication is implemented using Flask sessions.

Login credentials are hardcoded for simplicity:

Username: admin
Password: password12345

---

## What This Project Demonstrates

Flask routing and template rendering

Handling forms with GET and POST methods

Session-based authentication

File-based data storage using JSON

Basic CRUD operations

Clean UI styling with CSS

---

## Author

Hephzibah Grace\
Email: oredelight@gmail.com


---
Project from Roadmap.sh: https://roadmap.sh/projects/personal-blog
