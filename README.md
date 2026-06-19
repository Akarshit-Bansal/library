# 📚 Library Management System

A web-based Library Management System developed using **Django** and **SQLite** that helps libraries efficiently manage books, members, and borrowing records. The system provides an easy-to-use interface for handling daily library operations while maintaining accurate records of issued and returned books.

## 🚀 Features

* 📖 Book Management

  * Add, update, delete, and view books
  * Manage book details and availability

* 👥 Member Management

  * Register and manage library members
  * Maintain member information

* 🔄 Book Issue & Return

  * Issue books to members
  * Return books and update availability
  * Track borrowing history

* 🔍 Search Functionality

  * Search books by title, author, or category

* 🔐 Authentication System

  * Secure admin access
  * User login and management

* 📊 Admin Dashboard

  * Centralized management interface
  * Monitor library activities

## 🛠️ Technology Stack

* **Backend:** Python, Django
* **Database:** SQLite
* **Frontend:** HTML, CSS, JavaScript
* **UI Framework:** Bootstrap

## 📂 Project Structure

```text
library_mgmt/
│
├── manage.py
├── db.sqlite3
├── library_mgmt/
├── main/
├── templates/
├── static/
└── media/
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/library-management-system.git
```

### 2. Navigate to the Project Directory

```bash
cd library/library_mgmt
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows**

```bash
.venv\Scripts\activate
```

**Linux/Mac**

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install django
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

### 8. Open in Browser

```text
http://127.0.0.1:8000/
```

## 🎯 Objectives

* Digitize library operations
* Manage books and members efficiently
* Track issued and returned books
* Reduce manual record keeping
* Improve accessibility and organization

## 📈 Future Enhancements

* Fine Management System
* Email Notifications
* Barcode/QR Code Integration
* Online Book Reservation
* Reporting and Analytics
* REST API Support

## 👨‍💻 Author

**Akarshit Bansal**

Python Developer | Django Developer

---

⭐ If you find this project useful, consider giving it a star on GitHub.
