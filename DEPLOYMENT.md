# 🚀 Ubuntu Server Deployment Guide

Complete step-by-step guide to deploy the Electrical Machines Q&A Platform
on an Ubuntu 22.04 server using Gunicorn + Nginx.

---

## PART 1 — Ubuntu Server Setup

### 1.1 Update System
```bash
sudo apt update && sudo apt upgrade -y
```

### 1.2 Install Python, pip, and virtualenv
```bash
sudo apt install python3 python3-pip python3-venv -y
python3 --version  # Verify installation
```

### 1.3 Install MySQL
```bash
sudo apt install mysql-server -y
sudo systemctl start mysql
sudo systemctl enable mysql  # Auto-start on boot

# Secure MySQL installation
sudo mysql_secure_installation
```

### 1.4 Install Nginx
```bash
sudo apt install nginx -y
sudo systemctl start nginx
sudo systemctl enable nginx
```

### 1.5 Install system dependencies for mysqlclient
```bash
sudo apt install python3-dev default-libmysqlclient-dev build-essential pkg-config -y
```

---

## PART 2 — Database Setup

```bash
sudo mysql -u root -p
```

```sql
-- In MySQL shell:
CREATE DATABASE electrical_qa_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'qauser'@'localhost' IDENTIFIED BY 'StrongPassword123!';
GRANT ALL PRIVILEGES ON electrical_qa_db.* TO 'qauser'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

---

## PART 3 — Project Setup

### 3.1 Clone Your Project
```bash
cd /var/www
sudo mkdir electrical_qa
sudo chown $USER:$USER electrical_qa
cd electrical_qa
git clone https://github.com/yourusername/electrical-machines-qa.git .
```

### 3.2 Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn  # Production server
```

### 3.3 Configure .env
```bash
cp .env.example .env
nano .env
```

Edit these values:
```
SECRET_KEY=generate-a-new-long-random-string
DEBUG=False
OPENAI_API_KEY=sk-your-real-key
DB_NAME=electrical_qa_db
DB_USER=qauser
DB_PASSWORD=StrongPassword123!
DB_HOST=localhost
DB_PORT=3306
```

### 3.4 Run Migrations and Collect Static Files
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --no-input
```

---

## PART 4 — Gunicorn Setup

Gunicorn is a production-grade Python web server.
Django's built-in server is for development ONLY — never use it in production.

### 4.1 Test Gunicorn
```bash
gunicorn --workers 3 --bind 0.0.0.0:8000 core.wsgi:application
# Visit http://your-server-ip:8000 to verify it works
# Press Ctrl+C to stop
```

### 4.2 Create Systemd Service
This makes Gunicorn run automatically on system startup.

```bash
sudo nano /etc/systemd/system/electrical_qa.service
```

Paste this content:
```ini
[Unit]
Description=Electrical Machines Q&A Gunicorn Service
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/electrical_qa
ExecStart=/var/www/electrical_qa/venv/bin/gunicorn \
    --access-logfile - \
    --workers 3 \
    --bind unix:/var/www/electrical_qa/electrical_qa.sock \
    core.wsgi:application
EnvironmentFile=/var/www/electrical_qa/.env
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start the service:
```bash
sudo systemctl daemon-reload
sudo systemctl start electrical_qa
sudo systemctl enable electrical_qa  # Auto-start on boot
sudo systemctl status electrical_qa  # Check if running
```

---

## PART 5 — Nginx Configuration

Nginx acts as a reverse proxy:
Internet → Nginx (port 80) → Gunicorn (unix socket) → Django

### 5.1 Create Nginx Config
```bash
sudo nano /etc/nginx/sites-available/electrical_qa
```

Paste this:
```nginx
server {
    listen 80;
    server_name your_domain.com www.your_domain.com;
    # Replace with your actual domain or IP address

    # Serve static files directly (faster than going through Django)
    location /static/ {
        root /var/www/electrical_qa;
    }

    # Forward all other requests to Gunicorn
    location / {
        include proxy_params;
        proxy_pass http://unix:/var/www/electrical_qa/electrical_qa.sock;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header Host $host;
        proxy_redirect off;
    }
}
```

### 5.2 Enable Site
```bash
sudo ln -s /etc/nginx/sites-available/electrical_qa /etc/nginx/sites-enabled/
sudo nginx -t  # Test config for errors
sudo systemctl restart nginx
```

---

## PART 6 — Firewall Setup

```bash
sudo ufw allow OpenSSH
sudo ufw allow 'Nginx Full'
sudo ufw enable
sudo ufw status
```

---

## PART 7 — HTTPS with Let's Encrypt (Optional but Recommended)

```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your_domain.com -d www.your_domain.com
# Follow the prompts
# Certbot auto-renews the certificate
```

---

## ✅ Verification Checklist

- [ ] Server accessible at http://your-domain.com
- [ ] Can register a new user
- [ ] Can login
- [ ] Can ask a question and get AI answer
- [ ] History page shows previous questions
- [ ] Admin panel works at /admin/
- [ ] Static files (CSS/JS) loading correctly

---

## 🐛 Common Issues

**Static files not loading:**
```bash
python manage.py collectstatic --no-input
sudo systemctl restart electrical_qa nginx
```

**Database connection error:**
```bash
# Check MySQL is running
sudo systemctl status mysql
# Check .env credentials match MySQL user
```

**Gunicorn not starting:**
```bash
sudo journalctl -u electrical_qa -n 50  # View error logs
```

**Permission errors:**
```bash
sudo chown -R www-data:www-data /var/www/electrical_qa
sudo chmod -R 755 /var/www/electrical_qa
```
