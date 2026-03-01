# Django Blog Website

A full-featured blog application built with Django 4.1, Bootstrap 5, and SQLite. This is a complete blogging platform with user authentication, categories, comments, likes, and search functionality.

---

## 📋 Table of Contents

- [About the Project](#about-the-project)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [How to Run](#how-to-run)
- [Screenshots](#screenshots)
- [Future Enhancements](#future-enhancements)
- [License](#license)

---

## About the Project

This is a **Final Year Mini Project** - a fully functional blog website developed using Django framework. The application allows users to register, create blog posts, categorize them, comment on posts, and like/unlike posts. It includes search functionality and a custom admin dashboard for content management.

---

## ✨ Features

### User Features
- **User Authentication**: Registration, Login, Logout, Password Reset
- **Blog Posts**: Create, Read, Update, Delete (CRUD) operations
- **Categories**: Organize posts by categories
- **Comments**: Users can comment on posts
- **Likes**: Like/unlike posts
- **Search**: Full-text search across posts
- **User Profiles**: View user-specific posts

### Admin Features
- **Custom Admin Dashboard**: Enhanced admin interface
- **Post Management**: Create, edit, delete posts
- **Category Management**: Manage post categories
- **Comment Moderation**: Approve/delete comments
- **User Activity Tracking**: Track user interactions

### Security Features
- CSRF protection
- XSS protection
- SQL injection prevention
- Secure password hashing
- HTTPS enforcement (production)

---

## 🛠 Tech Stack

| Category | Technology |
|----------|------------|
| Backend | Django 4.1.6 |
| Frontend | HTML5, CSS3, Bootstrap 5 |
| Database | SQLite (development), PostgreSQL (production) |
| Deployment | Gunicorn, WhiteNoise |
| Python | 3.8+ |

---

## 📁 Project Structure

```
Blog-Website/
├── django_project/              # Django project directory
│   ├── blog/                   # Blog application
│   │   ├── migrations/         # Database migrations
│   │   ├── templates/         # HTML templates
│   │   │   └── blog/          # Blog templates
│   │   ├── admin.py           # Admin configuration
│   │   ├── apps.py            # App configuration
│   │   ├── models.py          # Database models
│   │   ├── urls.py            # URL routing
│   │   └── views.py           # View functions
│   ├── users/                 # Users application
│   │   ├── migrations/        # Database migrations
│   │   ├── templates/        # User templates
│   │   │   └── users/        # User templates
│   │   ├── admin.py           # Admin configuration
│   │   ├── apps.py            # App configuration
│   │   ├── forms.py           # Forms
│   │   ├── models.py          # User profile models
│   │   ├── signals.py         # Signals
│   │   ├── urls.py            # URL routing
│   │   └── views.py           # View functions
│   ├── django_project/        # Main project settings
│   │   ├── settings.py        # Django settings
│   │   ├── urls.py            # Main URL routing
│   │   ├── wsgi.py            # WSGI configuration
│   │   └── asgi.py            # ASGI configuration
│   ├── media/                 # User-uploaded files
│   │   └── profile_pics/      # Profile pictures
│   ├── static/                # Static files
│   │   └── blog/              # Blog static files
│   └── manage.py              # Django management script
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore file
├── Procfile                   # Deployment configuration
├── requirements.txt           # Python dependencies
├── runtime.txt               # Python runtime version
└── README.md                  # This file
```

---

## ⚙️ Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone the Repository**
   
```
bash
   git clone <repository-url>
   cd Blog-Website
   
```

2. **Create Virtual Environment**
   
```
bash
   python -m venv venv
   
```

3. **Activate Virtual Environment**
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`

4. **Install Dependencies**
   
```
bash
   pip install -r requirements.txt
   
```

5. **Run Migrations**
   
```
bash
   cd django_project
   python manage.py migrate
   
```

6. **Create Superuser (Admin)**
   
```
bash
   python manage.py createsuperuser
   
```

7. **Run Development Server**
   
```
bash
   python manage.py runserver
   
```

---

## 🚀 How to Run

### Development Mode
```
bash
# Navigate to project directory
cd django_project

# Run server
python manage.py runserver

# Open browser
# http://127.0.0.1:8000
```

### Access Admin Panel
```
URL: http://127.0.0.1:8000/admin
Username: <your-superuser-username>
Password: <your-superuser-password>
```

---

## 📸 Screenshots

> Add your project screenshots here:

1. **Home Page** - Shows all blog posts with pagination
2. **Post Detail** - Full post with comments and like button
3. **User Profile** - User profile with their posts
4. **Admin Dashboard** - Custom admin interface

---

## 🔮 Future Enhancements

- [ ] REST API implementation with Django REST Framework
- [ ] User follow system
- [ ] Post bookmarking
- [ ] Rich text editor for posts
- [ ] Social media sharing
- [ ] Email notifications
- [ ] Docker containerization
- [ ] CI/CD pipeline

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👨‍💻 Author

- **Your Name**
- **Email**: your.email@example.com
- **GitHub**: [your-github-username](https://github.com/your-username)

---

## 🙏 Acknowledgments

- Django Documentation
- Bootstrap Documentation
- Open source community
