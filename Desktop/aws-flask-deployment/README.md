# 🚀 AWS Flask Deployment Project

## 📌 Project Overview

This project demonstrates a production-style deployment of a Python Flask application on AWS EC2 using Gunicorn and Nginx.

The application was hosted on an Ubuntu Linux server and configured using reverse proxy architecture.

---

# 🛠️ Tech Stack

- AWS EC2
- Ubuntu Linux
- Python
- Flask
- Gunicorn
- Nginx

---

# 🏗️ Architecture Diagram

![Architecture](architecture-diagram.png)

---

# ⚙️ Project Workflow

```text
User Request
     ↓
Nginx Reverse Proxy
     ↓
Gunicorn Server
     ↓
Flask Application
     ↓
AWS EC2 Instance