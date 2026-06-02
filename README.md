⚡ Workspace — Project & Task Manager
A minimal, premium project management workspace built with Django and Chart.js. This application allows users to orchestrate high-level collaborative workspaces, track task progress distributions through interactive data visualizations, and manage execution flows with an elegant, modern user experience.

✨ Features
Premium Minimalist UI: Designed with a clean, high-contrast, modern interface inspired by professional design systems (Plus Jakarta Sans typography, sleek micro-interactions).

Unified Workspace & Task Tracking: Deep-dive navigation grids showing parent Projects nested with their respective child Tasks.

Interactive Data Metrics: Real-time task status distribution using dynamic Chart.js doughnut visualizations.

Full CRUD Lifecycle: Complete control over creating, reading, updating, and safely deleting projects and tasks.

Relational Integrity: Cascading deletions and updates mapped safely using Django's Object-Relational Mapping (ORM).

🛠️ Tech Stack
Backend Framework: Django 6.0

Database: SQLite (Default / Development)

Frontend Interface: Semantic HTML5, Vanilla CSS3 (Custom design variables ecosystem)

Data Visualization: Chart.js (via CDN)

Typography: Plus Jakarta Sans Google Font

📐 Architecture & Data Flow
The application relies on a One-to-Many relationship between Projects and Tasks. One project can house multiple trackable task nodes.

+-------------------+             +-------------------+
|    Project        |             |       Task        |
|-------------------|             |-------------------|
| - id (PK)         | 1       0..*| - id (PK)         |
| - title           |------------>| - project_id (FK) |
| - desc            |             | - title           |
|                   |             | - status          |
|                   |             | - priority        |
+-------------------+             +-------------------+
🚀 Getting Started
1. Prerequisites
Make sure you have Python 3.10+ installed on your operating system.

2. Installation & Setup
Clone this repository to your local directory setup:

Bash
git clone https://github.com/yourusername/taskmanager.git
cd taskmanager
Initialize a clean virtual environment and activate it:

Bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
Install the Django framework core dependencies:

Bash
pip install django
3. Run Database Migrations
Compile the models schema into your database storage:

Bash
python manage.py makemigrations
python manage.py migrate
4. Fire Up the Server
Boot up the local engineering development server:

Bash
python manage.py runserver
Open your browser and navigate to the application terminal:
👉 http://127.0.0.1:8000/projects/

📁 Project Directory Structure
Plaintext
taskmanager/
│
├── taskmanager/            # Core project settings suite
│   ├── __init__.py
│   ├── settings.py         # App definitions & configurations
│   ├── urls.py             # Global routing paths
│   └── wsgi.py
│
├── tasks/                  # Core application logic
│   ├── migrations/         # Database structural evolutions
│   ├── templates/myapp/    # Clean minimalist UI presentation tier
│   │   ├── base.html                 # Master global frame layout
│   │   ├── viewpage.html             # Command control deck & chart
│   │   ├── displayTaskProject.html   # Main workspace interaction ledger
│   │   ├── edit.html                 # Parent element dynamic updater
│   │   ├── updatetask.html           # Item task detail updating panel
│   │   └── project_confirm_delete.html
│   ├── models.py           # Relational schema (Project, Task)
│   ├── views.py            # Computational controller logic
│   └── urls.py             # App internal path networks
│
└── manage.py               # Django utility engine
📝 License
Distributed under the MIT License. See LICENSE for more information.
