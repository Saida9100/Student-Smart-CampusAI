# Student Smart Campus AI Management System

A complete production-quality **Student Smart Campus AI Management System** built with Python and Streamlit, utilizing a JSON file-based database.

## Project Overview

This dashboard allows administrators and educators to:
- Authenticate and manage user sessions securely using bcrypt.
- Manage student records (CRUD operations).
- Mark, view, and analyze daily attendance.
- Post and manage announcements and notices.
- Simulate AI-driven insights and attendance predictions.
- Review a comprehensive history of all activities performed on the platform.

## Features

- **Beautiful Modern UI**: Custom CSS with gradients, shadows, and animations.
- **Robust Authentication**: Input validation, password hashing, and user uniqueness checks.
- **JSON Database**: Zero-configuration local database that auto-generates files. No SQL required.
- **AI Assistant Mockup**: Interactive data insights and attendance risk predictions.
- **Responsive Charts**: Interactive Plotly visualizations for demographics and attendance.

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository_url>
   cd StudentSmartCampusAI
   ```

2. **Install dependencies:**
   Ensure you have Python 3.12+ installed.
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application locally:**
   ```bash
   streamlit run app.py
   ```

## Folder Structure

```
StudentSmartCampusAI/
│
├── app.py                  # Main entry point and routing
├── login.py                # Login interface
├── register.py             # Registration interface
├── dashboard.py            # Main analytics dashboard
├── students.py             # Student management module
├── attendance.py           # Attendance marking and stats
├── announcements.py        # Announcements module
├── notices.py              # Notice board module
├── history.py              # Activity audit log
├── settings.py             # Profile and password settings
├── ai_assistant.py         # AI insights and predictions
│
├── database/               # JSON data files (auto-generated)
│   ├── users.json
│   ├── students.json
│   ├── attendance.json
│   ├── announcements.json
│   ├── notices.json
│   └── history.json
│
├── utils/                  # Helper utilities
│   ├── auth.py             # Bcrypt and session logic
│   ├── database.py         # JSON CRUD operations
│   ├── helper.py           # Date, ID gen, logging
│   └── validation.py       # Input validation
│
├── assets/                 # Static assets
│   └── style.css           # Custom UI styling
│
├── requirements.txt        # Python dependencies
├── runtime.txt             # Python runtime version
├── render.yaml             # Render deployment config
└── README.md               # Project documentation
```

## Deployment on Render

This project is configured for seamless deployment on [Render](https://render.com).

1. Connect your GitHub repository to Render.
2. Select **Blueprint** and point it to the `render.yaml` file, or create a **Web Service** manually.
3. Render will use `requirements.txt` to install dependencies and `runtime.txt` to set the Python version.
4. The app will be served via the `startCommand` using Streamlit.

## Screenshots

![Dashboard Placeholder](https://via.placeholder.com/800x400.png?text=Dashboard+Preview)
![Attendance Placeholder](https://via.placeholder.com/800x400.png?text=Attendance+Module+Preview)
