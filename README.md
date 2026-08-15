# 📚 BookNest - Bookstore Management System

## Project Overview

BookNest is a web-based Bookstore Management System developed using Django and MySQL.

The system allows users to browse books, search for books, add books to a shopping cart, place orders, write reviews, and maintain a wishlist.

## Technologies Used

- Python
- Django
- MySQL
- HTML5
- CSS3
- JavaScript
- Bootstrap / CSS

## Features

- User Registration and Login
- Book Catalog
- Book Search
- Inventory Management
- Shopping Cart
- Checkout
- Order Management
- Order History
- Reviews and Ratings
- Wishlist
- Django Admin Panel

## Database

MySQL is used as the relational database.

Main models:

- Author
- Genre
- Book
- Review
- Cart
- CartItem
- Order
- OrderItem
- Wishlist

## How to Run

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL

## 2. Create Virtual Environment

Create a virtual environment for the project:

```bash
python -m venv venv

## 3. Activate Virtual Environment

For Windows:

```bash
venv\Scripts\activate

## 4. Install Dependencies

Install all required Python packages:

```bash
pip install -r requirements.txt

## 5. Configure MySQL

Create a MySQL database named:

```sql
CREATE DATABASE bookstore_db;

## 6. Run Migrations

Apply the database migrations:

```bash
python manage.py migrate

## 7. Start the Server

Start the Django development server:

```bash
python manage.py runserver

## 8. Project Structure

```text
bookstore_project/
│
├── bookstore/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── books/
│   ├── migrations/
│   ├── templates/
│   │   └── books/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── tests.py
│
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore

## 9. Features

- User Registration and Login
- User Logout
- Book Catalog
- Book Search
- Book Details
- Inventory and Stock Management
- Shopping Cart
- Checkout Process
- Shipping Address
- Payment Method Selection
- Order Creation
- Order History
- Order Status Tracking
- Reviews and Ratings
- Wishlist
- Django Admin Panel
- MySQL Database Integration

## 10. Internship Project

This project was developed as part of a Virtual Python Full Stack Internship.

### Project Name
Bookstore Management System

### Task ID
PY-EC-003

### Domain
E-Commerce

### Framework
Django

### Programming Language
Python

### Database
MySQL

### Internship Type
Virtual Python Full Stack Internship

## 11. Conclusion

BookNest is a Django-based Bookstore Management System that provides a complete online bookstore experience.

The project demonstrates Python Django development, MySQL database integration, user authentication, book management, shopping cart, checkout, order management, reviews, and wishlist functionality.

## Author

Developed as part of the Virtual Python Full Stack Internship.

## License

This project is developed for educational and internship purposes.