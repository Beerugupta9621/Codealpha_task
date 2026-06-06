# ShopDjango — Django E-Commerce

A full-featured e-commerce web app built with Django. Includes product listings, shopping cart, user auth, and order processing.

## Features
- 🛍️ Product listings with categories and search
- 🔍 Product detail pages with related items
- 🛒 Session-based shopping cart (add, update, remove)
- 👤 User registration, login, and profile
- 📦 Order creation and order history
- 🔧 Django Admin panel for managing products/orders/users

## Tech Stack
- **Backend**: Django 4.2, Python 3.10+
- **Database**: SQLite (dev) / PostgreSQL (prod)
- **Frontend**: Bootstrap 5 + Font Awesome + vanilla JS
- **Auth**: Django built-in auth
- **Forms**: django-crispy-forms

## Quick Start

### 1. Clone & set up environment
```bash
git clone https://github.com/YOUR_USERNAME/shopdjango.git
cd shopdjango

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure environment
```bash
cp .env.example .env
# Edit .env and set your SECRET_KEY
```

### 3. Run migrations & load sample data
```bash
python manage.py migrate
python manage.py loaddata apps/products/fixtures/sample_data.json
python manage.py createsuperuser
```

### 4. Start the server
```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000  
Admin: http://127.0.0.1:8000/admin

## Project Structure
```
ecommerce/
├── apps/
│   ├── accounts/       # User registration, login, profile
│   ├── products/       # Product & category models, listings
│   ├── cart/           # Session-based shopping cart
│   └── orders/         # Order creation and history
├── templates/          # HTML templates (Django template engine)
├── static/css/         # Custom CSS
├── ecommerce/          # Project settings & root URLs
├── manage.py
└── requirements.txt
```

## Push to GitHub
```bash
git init
git add .
git commit -m "Initial commit: Django e-commerce app"
git remote add origin https://github.com/YOUR_USERNAME/shopdjango.git
git push -u origin main
```

## Production Checklist
- Set `DEBUG=False` in `.env`
- Switch database to PostgreSQL
- Run `python manage.py collectstatic`
- Use gunicorn + nginx
- Add real Stripe keys for payments
