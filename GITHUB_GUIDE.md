# 📦 GitHub Submission Guide

## Step 1 — Create .gitignore
The .gitignore file tells Git which files NOT to track.
We NEVER want to commit .env (contains secrets) or venv (too large).

Create `.gitignore` in your project root:
```
# Python cache files
__pycache__/
*.pyc
*.pyo
*.pyd
.Python

# Virtual environment — never commit this
venv/
env/

# Environment variables — NEVER commit this (contains secrets!)
.env

# Django collected static files
staticfiles/

# Database files
*.sqlite3
*.db

# IDE files
.vscode/
.idea/
*.swp

# OS files
.DS_Store
Thumbs.db
```

## Step 2 — Initialize Git Repository
```bash
# Navigate to your project folder
cd electrical_machines_qa

# Initialize a new Git repository
git init
# This creates a hidden .git folder that tracks all changes

# Add the .gitignore file first
git add .gitignore
git commit -m "Add .gitignore"
```

## Step 3 — Stage and Commit All Files
```bash
# Add ALL files (Git respects .gitignore automatically)
git add .

# Check what's staged for commit
git status
# Green = will be committed
# Red = not tracked (check if it should be)

# Create your first commit
# -m "message" adds a commit message explaining what changed
git commit -m "Initial commit: Electrical Machines Q&A Platform

- Django project with MySQL database
- User authentication (register/login/logout)
- OpenAI API integration for AI-powered answers
- Question and answer storage
- Responsive Bootstrap 5 frontend
- Deployment configuration for Ubuntu"
```

## Step 4 — Create GitHub Repository
1. Go to https://github.com
2. Click the **+** button → "New repository"
3. Repository name: `electrical-machines-qa`
4. Description: "AI-powered Q&A platform for electrical machines"
5. Set to **Public** (for company review)
6. Do NOT initialize with README (we already have one)
7. Click **Create repository**

## Step 5 — Push to GitHub
```bash
# Link your local repo to GitHub
# Replace 'yourusername' with your actual GitHub username
git remote add origin https://github.com/yourusername/electrical-machines-qa.git

# Rename main branch to 'main' (modern standard)
git branch -M main

# Push your code to GitHub
# -u sets the upstream (future pushes just need 'git push')
git push -u origin main
```

## Step 6 — Verify on GitHub
1. Go to https://github.com/yourusername/electrical-machines-qa
2. Confirm all files are there
3. Confirm `.env` file is NOT there (it's in .gitignore)
4. Confirm README.md renders properly

## Step 7 — Fork and Pull Request (if required by company)
```bash
# If company gave you a repo to fork:
# 1. Go to the company's GitHub repo
# 2. Click "Fork" (top right)
# 3. Clone YOUR fork:
git clone https://github.com/yourusername/company-repo.git
cd company-repo

# 4. Add your code, then push
git add .
git commit -m "feat: Add Electrical Machines Q&A Platform"
git push origin main

# 5. Go to GitHub → your fork → "Compare & pull request"
# 6. Add description of what you built
# 7. Submit the PR
```

## Future Updates
```bash
# After making changes:
git add .
git commit -m "Brief description of what changed"
git push
```

## Useful Git Commands
```bash
git log --oneline     # See commit history
git diff              # See uncommitted changes
git status            # See what's staged/unstaged
git branch            # List branches
```
