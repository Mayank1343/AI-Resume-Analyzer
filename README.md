# AI Resume Analyzer

## Overview

AI Resume Analyzer is a clean Flask web application that lets users upload a PDF resume, paste a job description, and receive AI-driven resume analysis and improvement guidance. The tool stores results in a MySQL database and provides a history of completed analyses.

## Features

- User registration and login with secure password hashing
- PDF resume upload with file validation and size limit
- Job description input with content validation
- Google Gemini-powered resume analysis and scoring
- ATS score, strengths, weaknesses, missing keywords, suggestions, and feedback
- History of previous resume analyses
- Simple Bootstrap 5 UI with responsive layout

## Installation

1. Clone the repository or copy files into a project folder.
2. Create and activate a Python 3.12 virtual environment.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Database Setup

1. Start your local MySQL server.
2. Create a MySQL database and user:
   ```sql
   CREATE DATABASE resume_analyzer CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   CREATE USER 'resume_user'@'localhost' IDENTIFIED BY 'strong_password';
   GRANT ALL PRIVILEGES ON resume_analyzer.* TO 'resume_user'@'localhost';
   FLUSH PRIVILEGES;
   ```
3. Run the provided schema if needed:
   ```bash
   mysql -u resume_user -p resume_analyzer < schema.sql
   ```

## Environment Variables

Copy `.env.example` to `.env` and update values:

```env
SECRET_KEY=your-secret-key
GEMINI_API_KEY=your-gemini-api-key
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your-db-password
MYSQL_DB=resume_analyzer
MYSQL_PORT=3306
```

The app also supports `OPENAI_API_KEY` as a fallback environment variable name for compatibility.

## Running Locally

1. Ensure the `.env` file is present and configured.
2. Run the Flask application:
   ```bash
   python app.py
   ```
3. Open `http://127.0.0.1:5000` in your browser.

## Project Structure

- `app.py` - Flask application factory and startup file
- `config.py` - Application configuration and environment variables
- `extensions.py` - Flask extensions initialization
- `models.py` - SQLAlchemy ORM models
- `services/` - Business logic for resume parsing and Gemini integration
- `routes/` - Flask blueprints for authentication and main application flow
- `templates/` - Jinja2 templates for HTML pages
- `static/` - CSS and JavaScript assets
- `uploads/` - Stored uploaded PDF resumes

## Screenshots

### Dashboard

![Dashboard Screenshot](screenshots/dashboard.png)

### Result Page with ATS Score

![Result ATS Score Screenshot](screenshots/result-ats-score.png)

### Strengths and Weaknesses

![Strengths and Weaknesses Screenshot](screenshots/result-strengths-weaknesses.png)

## Future Improvements

- Add pagination for analysis history
- Add resume text preview and parsing details
- Introduce user profile settings
- Add analysis export to PDF or email

## Notes

- The OpenAI API key is required for analysis functionality.
- Resume files are stored in the local `uploads/` folder.
- The application uses SQLAlchemy ORM for secure database access.
- If the database tables are not created automatically, use `schema.sql` to create them manually.
