SSH Automation Using Pexpect (WSL Compatible)

This project demonstrates how to automate SSH login to a Raspberry Pi using Python and the pexpect library.

📌 Features

Automated SSH login

Handles password prompt

Works inside WSL

Interactive shell support

Easily extendable for embedded diagnostics

📦 Requirements

Python 3

WSL (Ubuntu recommended)

Raspberry Pi with SSH enabled

🔧 Setup

Create virtual environment:

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
▶ Usage
python3 pi_ssh_pexpect.py <IP> <USERNAME> <PASSWORD>

Example:

python3 pi_ssh_pexpect.py 192.168.1.50 pi raspberry
⚠ Security Notice

For production systems:

Use SSH key authentication

Avoid hardcoding passwords

Do not expose credentials publicly

Save and exit.

4️⃣ Step 4 – Create .gitignore

Open:

nano .gitignore

Add:

venv/
__pycache__/
*.pyc

This prevents uploading virtual environment and cache files.

5️⃣ Step 5 – Initialize Git Repository

Inside ssh-automation folder:

git init

Add files:

git add .

Commit:

git commit -m "Initial commit: SSH automation using pexpect"
6️⃣ Step 6 – Create GitHub Repository

Now go to:

👉 https://github.com

Click:

New Repository

Name it:

ssh-automation-pexpect

DO NOT initialize with README (since you already have one).

Click Create.

7️⃣ Step 7 – Connect Local Repo to GitHub

GitHub will show commands. Copy and run something like:

git remote add origin https://github.com/YOUR_USERNAME/ssh-automation-pexpect.git
git branch -M main
git push -u origin main

Enter GitHub credentials or token if asked.

8️⃣ Done ✅

Refresh GitHub page.

You should now see:

Script

README

Requirements file

Clean structure
