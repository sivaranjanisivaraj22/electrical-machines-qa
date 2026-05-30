# ⚡ Electrical Machines Q&A Platform

A full-stack web application where engineering students can ask questions about
electrical machines and receive AI-powered answers via OpenAI's ChatGPT API.

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Django 4.2 |
| Database | MySQL 8.0 |
| Frontend | HTML5, CSS3, Bootstrap 5 |
| AI | OpenAI GPT-3.5-turbo |
| Deployment | Ubuntu + Gunicorn + Nginx |

## 📁 Project Structure

```
electrical_machines_qa/
├── core/                    # Django project config
│   ├── settings.py          # All project settings
│   ├── urls.py              # Main URL routing
│   └── wsgi.py              # Production server entry point
│
├── accounts/                # User authentication app
│   ├── views.py             # Login, Register, Logout logic
│   ├── forms.py             # Registration and Login forms
│   └── urls.py              # /accounts/ URL patterns
│
├── qa/                      # Q&A feature app
│   ├── models.py            # Question and Answer database models
│   ├── views.py             # Ask, History, Detail views
│   ├── forms.py             # Question submission form
│   ├── urls.py              # /qa/ URL patterns
│   ├── admin.py             # Admin panel registration
│   └── openai_service.py    # OpenAI API integration
│
├── templates/               # HTML templates
│   ├── base.html            # Master template (navbar, footer)
│   ├── accounts/
│   │   ├── login.html
│   │   └── register.html
│   └── qa/
│       ├── home.html
│       ├── ask_question.html
│       ├── question_detail.html
│       └── history.html
│
├── static/                  # CSS, JS, images
│   ├── css/style.css
│   └── js/main.js
│
├── .env                     # Secret keys (DO NOT commit to Git)
├── .env.example             # Template for .env (safe to commit)
├── requirements.txt         # Python package list
└── manage.py                # Django management tool
```

## 🚀 Local Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/electrical-machines-qa.git
cd electrical-machines-qa
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate      # Linux/Mac
# OR: venv\Scripts\activate   # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
```bash
cp .env.example .env
# Now edit .env with your actual values:
nano .env
```

### 5. Set Up MySQL Database
```sql
-- Run these in MySQL:
CREATE DATABASE electrical_qa_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'qauser'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON electrical_qa_db.* TO 'qauser'@'localhost';
FLUSH PRIVILEGES;
```

### 6. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create Admin User
```bash
python manage.py createsuperuser
```

### 8. Run Development Server
```bash
python manage.py runserver
```

Visit: http://localhost:8000

## 🔑 Getting Your OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Click "Create new secret key"
3. Copy the key (starts with `sk-`)
4. Add to your `.env` file: `OPENAI_API_KEY=sk-your-key-here`

**Note:** OpenAI charges per API call. For development, costs are very low
(a few cents per 100 questions).

## 🌐 Ubuntu Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for full production deployment guide.

## 🧪 Features

- ✅ User registration and login
- ✅ Ask questions about electrical machines
- ✅ AI-powered answers via ChatGPT
- ✅ Save all Q&A history
- ✅ Paginated history view
- ✅ Responsive Bootstrap 5 UI
- ✅ Admin dashboard
- ✅ Delete questions
- ✅ Copy answer to clipboard
- ✅ Character counter
- ✅ Quick suggestion buttons

## 📚 Topics Covered

- DC Motors and Generators
- Transformers
- Induction Motors
- Synchronous Machines
- Special Machines (Stepper, Servo, BLDC)
- Electrical formulas and calculations
