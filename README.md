# Audit Manager - Flask Application

A modern web application for managing audits, audit findings, and corrective actions (CAPA) for regulatory compliance.

## Features

- **Audit Management**: Schedule and track audits
- **Audit Findings**: Record and manage non-compliance issues
- **Corrective Actions**: Track CAPA items with assignments
- **Auditor Management**: Maintain auditor records and training
- **Email Notifications**: Automatic notifications for assignments
- **User Management**: Employee and user management system

## Technology Stack

- **Backend**: Flask (Python)
- **Database**: PostgreSQL (or SQLite for development)
- **Frontend**: Bootstrap 5 + Material Design 3
- **Authentication**: Flask-Login
- **Email**: Flask-Mail

## Quick Start

### Prerequisites

- Python 3.8+
- PostgreSQL (optional - uses SQLite by default)

### Installation

1. Navigate to the application directory:
   ```bash
   cd /srv/auditmanager/flask_app
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure environment variables:
   ```bash
   cp .env.example .env
   # Edit .env file with your settings
   ```

4. Run the application:
   ```bash
   python run.py
   ```

5. Access the application:
   - URL: http://localhost:5000
   - Default login:
     - Username: `admin`
     - Password: `admin123`

## Configuration

### Database

By default, the application uses SQLite for quick setup. To use PostgreSQL:

1. Install PostgreSQL and create a database:
   ```sql
   CREATE DATABASE auditmanager;
   CREATE USER audituser WITH PASSWORD 'auditpass';
   GRANT ALL PRIVILEGES ON DATABASE auditmanager TO audituser;
   ```

2. Update `.env` file:
   ```
   DATABASE_URL=postgresql://audituser:auditpass@localhost:5432/auditmanager
   ```

### Email Notifications

To enable email notifications, configure SMTP settings in `.env`:

```
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
MAIL_DEFAULT_SENDER=your-email@gmail.com
```

## Application Structure

```
flask_app/
├── app/
│   ├── models/          # Database models
│   ├── routes/          # Application routes/views
│   ├── templates/       # HTML templates
│   ├── static/          # Static files (CSS, JS, images)
│   └── utils/           # Utility functions
├── migrations/          # Database migrations
├── config.py            # Application configuration
├── run.py              # Application entry point
└── requirements.txt    # Python dependencies
```

## Default Accounts

**Admin Account:**
- Username: admin
- Password: admin123
- **Important**: Change this password after first login!

## Features Overview

### 1. Home Dashboard
- Statistics overview
- Quick access to key features
- Recent audits list

### 2. Manage Audits
- Create and schedule audits
- Assign auditors
- Track audit progress
- Record audit findings

### 3. Audit Findings
- View all findings
- Filter by assigned user
- Track corrective actions
- Close completed findings

### 4. My Findings
- Personal view of assigned findings
- Track resolution progress
- Add immediate actions

### 5. My Actions
- View assigned corrective actions
- Mark actions as complete
- Track deadlines

### 6. Auditors
- Register and manage auditors
- Track training dates
- View audit history

### 7. Settings
- Manage employees/users
- Configure audit types
- Define audit statuses

## Development

### Running in Development Mode

```bash
export FLASK_ENV=development
python run.py
```

### Running in Production

1. Install Gunicorn:
   ```bash
   pip install gunicorn
   ```

2. Run with Gunicorn:
   ```bash
   gunicorn -w 4 -b 0.0.0.0:5000 run:app
   ```

## Security Notes

1. Change the default admin password immediately
2. Use strong SECRET_KEY in production
3. Enable HTTPS in production
4. Configure proper PostgreSQL permissions
5. Never commit .env file with credentials

## Support

For issues or questions, refer to the application logs or contact your system administrator.

## License

Internal use only
