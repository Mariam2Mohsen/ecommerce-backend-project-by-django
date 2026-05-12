# Django REST API E-Commerce Project

## 📌 Overview
This is a backend API for an e-commerce system built with Django and Django REST Framework.

It supports:
- User authentication (JWT)
- Product catalog
- Shopping cart
- Order management
- Payment system (mock webhook)
- Admin dashboard

---

## ⚙️ Tech Stack
- Python
- Django
- Django REST Framework
- PostgreSQL
- JWT Authentication

---

## 🚀 Setup Instructions

```bash
git clone <repo-url>
cd store_api
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver