# GatherUp Event Registration System

> A modern, full-stack event discovery and registration platform built with Django and MongoDB. Streamline event management, user registrations, and organizer dashboards with a clean, responsive single-page application.

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)
![Django](https://img.shields.io/badge/Django-6.0.6+-green?style=flat-square&logo=django)
![MongoDB](https://img.shields.io/badge/MongoDB-4.17+-green?style=flat-square&logo=mongodb)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

---

## 📋 Overview

**GatherUp** is a comprehensive event management and registration system designed to simplify the entire lifecycle of event discovery and attendance. Whether you're an event attendee looking for local tech conferences, networking meetups, or conferences, or an organizer managing registrations at scale, GatherUp provides an intuitive interface and robust backend infrastructure.

The system manages everything from user authentication and event creation to capacity management and registration tracking, with role-based access control to distinguish between regular attendees and event organizers.

---

## ✨ Key Features

### For Attendees
- **User Authentication**: Secure signup and login with email verification
- **Event Discovery**: Browse and search through a curated list of events with detailed information
- **Event Registration**: One-click registration for events with real-time capacity tracking
- **Registration Management**: View all registered events and cancel registrations when plans change
- **Personal Dashboard**: Track your upcoming and past events in one place

### For Organizers & Administrators
- **Event Creation**: Create and publish events with detailed descriptions, times, and capacities
- **Capacity Management**: Set event capacity limits and track real-time attendance numbers
- **Registration Management**: View all attendees registered for each event
- **Event Administration**: Delete events and manage all associated registrations
- **Organizer Dashboard**: Dedicated admin interface with professional navy and teal theme

### System Features
- **Real-time Capacity Tracking**: Automatic capacity validation prevents overbooking
- **Duplicate Registration Prevention**: Users cannot register for the same event twice
- **Responsive Design**: Mobile-friendly interface that works across all devices
- **RESTful API**: Clean, well-documented JSON API for frontend and third-party integrations
- **Hybrid Database Architecture**: SQLite for authentication, MongoDB for event data (scalable)
- **Error Handling**: Comprehensive error messages with appropriate HTTP status codes

---

## 🏗️ Architecture

### System Design

```
┌─────────────────────────────────────────────────────────┐
│          GatherUp Event Registration System              │
├─────────────────────────────────────────────────────────┤
│                                                           │
│  Frontend: Single Page Application (SPA)                 │
│  ├─ HTML/CSS/JavaScript                                  │
│  ├─ Vanilla JS (no framework dependencies)               │
│  ├─ Light Mode & Admin Mode Themes                       │
│  └─ Responsive Design (Mobile + Desktop)                 │
│                                                           │
├─────────────────────────────────────────────────────────┤
│  Backend: Django REST API (Python)                       │
│  ├─ User Authentication Layer                            │
│  ├─ Event Management Endpoints                           │
│  ├─ Registration Management Endpoints                    │
│  └─ Admin/Organizer Endpoints                            │
│                                                           │
├─────────────────────────────────────────────────────────┤
│  Database Layer                                           │
│  ├─ SQLite3: Django Auth (Users, Groups, Permissions)    │
│  └─ MongoDB: Events & Registrations Collections          │
│                                                           │
└─────────────────────────────────────────────────────────┘
```

### Technology Stack

| Layer | Technology | Version |
|-------|-----------|---------|
| **Backend Framework** | Django | 6.0.6+ |
| **Language** | Python | 3.8+ |
| **Primary Database** | MongoDB | 4.17.0+ |
| **Auth Database** | SQLite3 | - |
| **ORM** | Django ORM | - |
| **API Format** | JSON/REST | - |
| **Frontend** | HTML5, CSS3, Vanilla JS | - |

### Database Schema

#### SQLite (Django Authentication)
- **Users**: Built-in Django user model with username, email, password, permissions
- **Auth Tables**: groups, permissions, user_groups, user_user_permissions

#### MongoDB

**`events` Collection**
```javascript
{
  _id: ObjectId,
  title: String,
  description: String,
  date: String,           // Format: YYYY-MM-DD
  time: String,           // Format: HH:MM
  location: String,
  capacity: Number,
  registered_count: Number,
  organizer_id: Number    // References Django User.id
}
```

**`registrations` Collection**
```javascript
{
  _id: ObjectId,
  user_id: Number,        // References Django User.id
  event_id: String,       // References events._id
  registered_at: String,  // ISO 8601 timestamp
  status: String          // Values: 'active', 'cancelled'
}
```

---

## 🚀 Getting Started

### Prerequisites

Before you begin, ensure you have the following installed on your system:

- **Python 3.8+** - Download from [python.org](https://www.python.org/downloads/)
- **MongoDB 4.17+** - Download from [mongodb.com](https://www.mongodb.com/try/download/community)
- **pip** - Usually comes with Python
- **Virtual Environment** - Built-in with Python 3.8+

### Installation Steps

#### 1. Clone or Download the Project

```bash
# Navigate to your project directory
cd path/to/task\ 2
```

#### 2. Create and Activate a Virtual Environment

**On Windows (Command Prompt or PowerShell):**
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate
```

#### 3. Install Required Dependencies

```bash
# Install packages from requirements.txt
pip install -r requirements.txt
```

This installs:
- `Django>=6.0.6` - Web framework
- `pymongo>=4.17.0` - MongoDB driver

#### 4. Ensure MongoDB is Running

**On Windows:**
```bash
# Install MongoDB as a service or run it directly
mongod
```

**On macOS (with Homebrew):**
```bash
brew services start mongodb-community
```

**On Linux:**
```bash
sudo systemctl start mongod
```

MongoDB should be running on `mongodb://localhost:27017/` by default.

#### 5. Set Up Database and Initial Data

```bash
# Run the setup script to create admin user and mock events
python setup_data.py
```

This will:
- Create a default admin/organizer account: `admin` / `admin123`
- Create 4 sample events with Indian tech conference themes
- Initialize MongoDB collections

#### 6. Run the Development Server

**Using the provided batch file (Windows):**
```bash
# Simply run the batch file (auto-opens browser)
run.bat
```

**Or manually:**
```bash
# Start the Django development server
python manage.py runserver

# Server will be available at http://127.0.0.1:8000/
```

---

## 📖 Usage Guide

### For End Users

#### 1. Signing Up
- Navigate to the landing page at `http://127.0.0.1:8000/`
- Click the **"Sign Up"** button
- Enter your username, email, and password
- You'll be automatically logged in after signup

#### 2. Browsing Events
- Once logged in, view all available events on the home page
- Each event card displays:
  - Event title and description
  - Date, time, and location
  - Current registration count vs. capacity
  - Register button (if capacity available)

#### 3. Registering for an Event
- Click the **"Register"** button on any event card
- Confirmation message appears
- Event appears in your **"My Events"** dashboard
- Cannot register twice for the same event (validation prevents duplicates)

#### 4. Managing Your Registrations
- Click **"My Events"** in the navigation
- View all your registered events with full details
- Click **"Cancel Registration"** to remove yourself from an event
- Capacity counter updates automatically

#### 5. Logging Out
- Click the user menu (top-right corner)
- Select **"Logout"**

### For Administrators/Organizers

#### 1. Accessing Admin Panel
- Login with admin credentials: `admin` / `admin123` (created during setup)
- Admin users see a dedicated **Admin Panel** with professional theme
- Admin-specific navigation options appear in the header

#### 2. Creating an Event
- Click **"Create Event"** (admin-only button)
- Fill in event details:
  - Title (required)
  - Description (optional)
  - Date (required, format: YYYY-MM-DD)
  - Time (required, format: HH:MM)
  - Location (required)
  - Capacity (required, positive number)
- Event is immediately published and visible to all users

#### 3. Managing Event Registrations
- Click an event to view details
- Click **"View Registrations"** (admin only)
- See all attendees with usernames and emails
- Real-time capacity tracking

#### 4. Deleting Events
- Click the event
- Click **"Delete Event"** (admin only, red button)
- All associated registrations are automatically cancelled
- Confirmation is shown

#### 5. Admin Dashboard Statistics
- View total events created
- View total registrations across system
- Monitor capacity utilization

### Default Admin Account
```
Username: admin
Email: admin@example.com
Password: admin123
```

> ⚠️ **Important**: Change the admin password in production! Modify it via Django admin panel.

---

## 🔌 API Reference

The system provides a comprehensive RESTful JSON API. All endpoints are CSRF-exempt for API calls and return JSON responses.

### Base URL
```
http://127.0.0.1:8000/api/
```

### Authentication Endpoints

#### Sign Up
```http
POST /api/auth/signup/
Content-Type: application/json

{
  "username": "dhruvin_patel",
  "email": "dhruvin@example.com",
  "password": "secure_password"
}
```

**Response (201 Created):**
```json
{
  "message": "Signup successful",
  "user": {
    "id": 1,
    "username": "dhruvin_patel",
    "email": "dhruvin@example.com",
    "is_admin": false
  }
}
```

#### Login
```http
POST /api/auth/login/
Content-Type: application/json

{
  "username": "dhruvin_patel",
  "password": "secure_password"
}
```

**Response (200 OK):**
```json
{
  "message": "Login successful",
  "user": {
    "id": 1,
    "username": "dhruvin_patel",
    "email": "dhruvin@example.com",
    "is_admin": false
  }
}
```

#### Logout
```http
POST /api/auth/logout/
```

**Response (200 OK):**
```json
{
  "message": "Logged out successfully"
}
```

#### Get Current User
```http
GET /api/auth/user/
```

**Response (200 OK):**
```json
{
  "authenticated": true,
  "user": {
    "id": 1,
    "username": "dhruvin_patel",
    "email": "dhruvin@example.com",
    "is_admin": false
  }
}
```

### Event Management Endpoints

#### Get All Events
```http
GET /api/events/
```

**Response (200 OK):**
```json
{
  "events": [
    {
      "_id": "507f1f77bcf86cd799439011",
      "title": "India Tech Summit 2026",
      "description": "Leading tech conference...",
      "date": "2026-07-24",
      "time": "09:00",
      "location": "Bengaluru, Karnataka",
      "capacity": 250,
      "registered_count": 42,
      "organizer_id": 1
    }
  ]
}
```

#### Get Event Details
```http
GET /api/events/<event_id>/
```

**Response (200 OK):**
```json
{
  "event": {
    "_id": "507f1f77bcf86cd799439011",
    "title": "India Tech Summit 2026",
    "description": "Leading tech conference...",
    "date": "2026-07-24",
    "time": "09:00",
    "location": "Bengaluru, Karnataka",
    "capacity": 250,
    "registered_count": 42,
    "organizer_id": 1
  }
}
```

#### Create Event (Admin Only)
```http
POST /api/events/create/
Content-Type: application/json
Authorization: Required (admin user)

{
  "title": "New Tech Meetup",
  "description": "Join us for an exciting meetup",
  "date": "2026-08-15",
  "time": "18:30",
  "location": "New Delhi",
  "capacity": 100
}
```

**Response (201 Created):**
```json
{
  "message": "Event created successfully",
  "event": {
    "_id": "507f1f77bcf86cd799439012",
    "title": "New Tech Meetup",
    "description": "Join us for an exciting meetup",
    "date": "2026-08-15",
    "time": "18:30",
    "location": "New Delhi",
    "capacity": 100,
    "registered_count": 0,
    "organizer_id": 1
  }
}
```

#### Delete Event (Admin Only)
```http
POST /api/events/<event_id>/delete/
Authorization: Required (admin user)
```

**Response (200 OK):**
```json
{
  "message": "Event and associated registrations deleted successfully"
}
```

### Registration Endpoints

#### Register for Event
```http
POST /api/registrations/register/
Content-Type: application/json
Authorization: Required (authenticated user)

{
  "event_id": "507f1f77bcf86cd799439011"
}
```

**Response (201 Created):**
```json
{
  "message": "Successfully registered for event"
}
```

#### Get My Registrations
```http
GET /api/registrations/my/
Authorization: Required
```

**Response (200 OK):**
```json
{
  "registrations": [
    {
      "_id": "507f1f77bcf86cd799439013",
      "user_id": 1,
      "event_id": "507f1f77bcf86cd799439011",
      "registered_at": "2026-06-19T10:30:00.000000",
      "status": "active",
      "event": {
        "_id": "507f1f77bcf86cd799439011",
        "title": "India Tech Summit 2026",
        "description": "Leading tech conference...",
        "date": "2026-07-24",
        "time": "09:00",
        "location": "Bengaluru, Karnataka",
        "capacity": 250,
        "registered_count": 42,
        "organizer_id": 1
      }
    }
  ]
}
```

#### Cancel Registration
```http
POST /api/registrations/cancel/
Content-Type: application/json
Authorization: Required

{
  "registration_id": "507f1f77bcf86cd799439013"
}
```

**Response (200 OK):**
```json
{
  "message": "Registration cancelled successfully"
}
```

#### Get Event Registrations (Admin Only)
```http
GET /api/events/<event_id>/registrations/
Authorization: Required (admin user)
```

**Response (200 OK):**
```json
{
  "registrations": [
    {
      "_id": "507f1f77bcf86cd799439013",
      "user_id": 1,
      "event_id": "507f1f77bcf86cd799439011",
      "registered_at": "2026-06-19T10:30:00.000000",
      "status": "active",
      "user": {
        "username": "dhruvin_patel",
        "email": "dhruvin@example.com"
      }
    }
  ]
}
```

### Error Responses

All errors follow a consistent format:

```json
{
  "error": "Description of what went wrong"
}
```

**Common Status Codes:**
- `200 OK` - Request successful
- `201 Created` - Resource created
- `400 Bad Request` - Invalid input or validation failed
- `401 Unauthorized` - Authentication required
- `403 Forbidden` - Permission denied (insufficient privileges)
- `404 Not Found` - Resource not found
- `405 Method Not Allowed` - Wrong HTTP method
- `500 Internal Server Error` - Server error

---

## 📁 Project Structure

```
task 2/
├── README.md                          # This file
├── requirements.txt                   # Python dependencies
├── db.sqlite3                         # SQLite database (auth)
├── manage.py                          # Django CLI
├── run.bat                            # Windows startup script
├── setup_data.py                      # Database initialization
├── show_mongo_data.py                 # MongoDB data viewer
│
├── event_system/                      # Django project settings
│   ├── __init__.py
│   ├── asgi.py                        # ASGI configuration (deployment)
│   ├── settings.py                    # Django settings & configuration
│   ├── urls.py                        # Root URL routing
│   └── wsgi.py                        # WSGI configuration (deployment)
│
├── events/                            # Main Django app
│   ├── __init__.py
│   ├── admin.py                       # Django admin configuration
│   ├── apps.py                        # App configuration
│   ├── db.py                          # MongoDB connection module
│   ├── models.py                      # Django ORM models (auth only)
│   ├── tests.py                       # Unit tests
│   ├── urls.py                        # App URL routing
│   ├── views.py                       # API views and logic
│   │
│   ├── migrations/                    # Django migrations
│   │   └── __init__.py
│   │
│   └── templates/                     # HTML templates
│       └── index.html                 # Single Page Application (SPA)
│
└── venv/                              # Virtual environment (after setup)
    └── Scripts/                       # Python executables
```

### Key Files Explained

| File | Purpose |
|------|---------|
| `manage.py` | Django management CLI - run servers, migrations, etc. |
| `settings.py` | Django configuration (databases, apps, middleware, security) |
| `urls.py` | URL routing - maps HTTP requests to views |
| `views.py` | API logic - handles all business logic for requests |
| `db.py` | MongoDB connection helper - establishes and manages DB connection |
| `index.html` | Single Page Application - frontend UI |
| `setup_data.py` | Initialization script - creates admin user and sample events |
| `show_mongo_data.py` | Utility - displays MongoDB data in the terminal |

---

## 🛠️ Environment Configuration

### Configuration Settings

Configuration is managed in `event_system/settings.py`:

```python
# Database Configuration
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# MongoDB Configuration
MONGO_URI = 'mongodb://localhost:27017/'
MONGO_DB_NAME = 'event_registration_db'

# Security
SECRET_KEY = 'django-insecure-...'  # Change in production!
DEBUG = True                         # Set False in production
ALLOWED_HOSTS = ['*']               # Restrict in production
```

### Production Deployment Checklist

- [ ] Change `SECRET_KEY` to a secure random value
- [ ] Set `DEBUG = False`
- [ ] Update `ALLOWED_HOSTS` with your domain(s)
- [ ] Set up MongoDB with authentication
- [ ] Use environment variables for sensitive data
- [ ] Enable HTTPS/SSL
- [ ] Set up proper logging
- [ ] Run `python manage.py collectstatic` for static files
- [ ] Use a production WSGI server (Gunicorn, uWSGI)
- [ ] Set up database backups

---

## 🚀 Deployment

### Running in Development

```bash
# Activate virtual environment
venv\Scripts\activate

# Start MongoDB
mongod

# Run Django server
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

### Deploying to Production

The project includes WSGI and ASGI configurations for production deployment:

#### Using Gunicorn (Recommended)

```bash
# Install Gunicorn
pip install gunicorn

# Run with Gunicorn
gunicorn event_system.wsgi --bind 0.0.0.0:8000
```

#### Using Docker (Optional)

Create a `Dockerfile`:
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "event_system.wsgi", "--bind", "0.0.0.0:8000"]
```

#### Environment Variables

Create a `.env` file for sensitive configuration:
```env
SECRET_KEY=your-secure-secret-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/
MONGO_DB_NAME=event_registration_db
```

---

## 🔐 Security Considerations

### Current Implementation
- **CSRF Protection**: Enabled via Django middleware
- **Password Hashing**: Django's PBKDF2 algorithm
- **Session Management**: Django sessions with cookies
- **Input Validation**: Server-side validation on all endpoints
- **Authorization**: Role-based access control (admin vs. regular users)

### Security Recommendations for Production

1. **Use HTTPS**: Enforce encrypted connections only
2. **API Keys**: Implement API key authentication for third-party integrations
3. **Rate Limiting**: Prevent brute-force attacks
4. **SQL Injection Prevention**: Already handled by Django ORM
5. **MongoDB Injection Prevention**: Implemented via PyMongo with proper validation
6. **CORS Configuration**: Enable if serving frontend from different domain
7. **Secrets Management**: Use environment variables or secret managers
8. **Audit Logging**: Log all admin actions
9. **Regular Updates**: Keep Django and dependencies current
10. **Security Headers**: Configure X-Frame-Options, X-Content-Type-Options, etc.

---

## 📊 Viewing MongoDB Data

Use the provided utility script to inspect MongoDB collections:

```bash
python show_mongo_data.py
```

Output example:
```
==================================================
      DATABASE: event_registration_db
==================================================

[COLLECTION: events] (4 documents)
--------------------------------------------------
Event #1:
{
  "_id": "507f1f77bcf86cd799439011",
  "title": "India Tech Innovators Summit 2026",
  "date": "2026-07-24",
  ...
}

[COLLECTION: registrations] (5 documents)
--------------------------------------------------
Registration #1:
{
  "_id": "507f1f77bcf86cd799439013",
  "user_id": 1,
  "event_id": "507f1f77bcf86cd799439011",
  ...
}
```

---

## 🧪 Testing

### Running Tests

```bash
# Run all tests
python manage.py test

# Run tests for specific app
python manage.py test events

# Run with verbose output
python manage.py test --verbosity=2
```

### Manual Testing Workflow

1. **User Registration**
   - Sign up with new account
   - Verify email is stored
   - Try duplicate username (should fail)

2. **Event Registration**
   - Register for available event
   - Try registering again (should fail with "already registered")
   - Check capacity doesn't exceed limit
   - View in "My Events"

3. **Admin Functions**
   - Login as admin
   - Create new event
   - View registrations for event
   - Delete event
   - Verify all registrations are cancelled

---

## 🐛 Troubleshooting

### MongoDB Connection Error

**Error:** `Could not connect to MongoDB at mongodb://localhost:27017/`

**Solution:**
```bash
# Ensure MongoDB is running
mongod

# Check if MongoDB is accessible
mongosh  # or mongo command

# Verify connection string in settings.py
# Default: mongodb://localhost:27017/
```

### Port Already in Use

**Error:** `Port 8000 is already in use`

**Solution:**
```bash
# Use a different port
python manage.py runserver 8080

# Or kill the process using port 8000 (Windows)
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### Virtual Environment Issues

**Error:** `django: No module named django`

**Solution:**
```bash
# Ensure venv is activated
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Database Reset

**To start with fresh data:**
```bash
# Delete SQLite database
rm db.sqlite3

# Reinitialize MongoDB collections
python setup_data.py
```

---

## 📝 Database Utilities

### Django Shell

Access Python shell with Django context:

```bash
python manage.py shell
```

**Example queries:**
```python
from django.contrib.auth.models import User

# Get all users
users = User.objects.all()

# Get specific user
admin = User.objects.get(username='admin')

# Create user
user = User.objects.create_user(
    username='newuser',
    email='user@example.com',
    password='password123'
)
```

### MongoDB Shell

```bash
mongosh
use event_registration_db
db.events.find()
db.registrations.find()
```

---

## 📚 Additional Resources

### Official Documentation
- [Django 6.0 Documentation](https://docs.djangoproject.com/en/6.0/)
- [PyMongo Documentation](https://pymongo.readthedocs.io/)
- [MongoDB Manual](https://docs.mongodb.com/manual/)

### Related Topics
- [REST API Best Practices](https://restfulapi.net/)
- [Django Security](https://docs.djangoproject.com/en/6.0/topics/security/)
- [MongoDB Data Modeling](https://docs.mongodb.com/manual/data-modeling/)

---

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. **Fork the repository** and create a feature branch
2. **Follow PEP 8** style guide for Python code
3. **Write tests** for new features
4. **Update documentation** for changes
5. **Submit a pull request** with detailed description

### Code Style

```python
# Use descriptive names
def api_register_event(request):
    """Register user for event"""
    pass

# Add docstrings
def serialize_mongo_doc(doc):
    """Convert MongoDB document to JSON-serializable dict"""
    pass

# Handle errors gracefully
try:
    result = operation()
except SpecificException as e:
    return JsonResponse({'error': str(e)}, status=400)
```

---

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

---

## 👨‍💻 Author

Created as an internship project demonstrating full-stack web development with Django and MongoDB.

---

## 📞 Support

For issues or questions:

1. **Check existing documentation** - Most answers are in the README
2. **Review error messages** - They provide specific guidance
3. **Consult troubleshooting section** - Common issues are addressed
4. **Check MongoDB and Django logs** - Provides detailed error context
5. **Review API endpoint examples** - Ensure request format is correct

---

## 🎯 Future Enhancements

Potential features for future versions:

- [ ] Event search and filtering by date/location
- [ ] Email notifications for registrations
- [ ] QR code generation for check-ins
- [ ] Event categories and tags
- [ ] User ratings and reviews
- [ ] Event ticketing with payment integration
- [ ] Social features (sharing, following)
- [ ] Advanced analytics dashboard
- [ ] Mobile app (iOS/Android)
- [ ] Real-time notifications with WebSockets

---

**Last Updated:** June 2026  
**Version:** 1.0.0  
**Status:** Production Ready