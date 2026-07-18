# 🎬 Movie Ticket Booking System

## 📌 Project Description
Movie Ticket Booking System is a Python-based console application developed using Object-Oriented Programming (OOP) concepts and PostgreSQL database. It allows users to manage movies, shows, customers, seat bookings, cancellations, and reports.

---

## 🛠 Technologies Used

- Python 3
- PostgreSQL
- pgAdmin 4
- psycopg2
- Object-Oriented Programming (OOP)

---

## 📁 Project Files

| File | Description |
|------|-------------|
| main.py | Main menu and program execution |
| theatre.py | Business logic and SQL operations |
| models.py | OOP classes (Person, Customer, Movie, Show, Seat, Booking) |
| db_config.py | PostgreSQL database connection |
| schema.sql | Database schema (tables and constraints) |
| README.md | Project documentation |

---

## 🗄 Database Tables

- movies
- shows
- customers
- seats
- bookings

---

## ✨ Features

- Add Movie
- View Movies
- Add Show
- View Shows
- Register Customer
- Book Ticket
- Cancel Ticket
- View Booking History
- Revenue Report
- Most Booked Movie Report
- Seat Availability Check
- Double Booking Prevention

---

## 🔹 OOP Concepts Used

- Inheritance
- Encapsulation
- Constructors
- Method Overriding
- Classes & Objects

---

## 🔹 Database Concepts Used

- Primary Key
- Foreign Key
- SQL JOIN
- Aggregate Functions
- GROUP BY
- COUNT()
- SUM()
- Constraints
- Transactions

---

## ⚙️ Setup Instructions

### 1. Create Database

```sql
CREATE DATABASE movie_booking_db;
```

### 2. Run Schema

Execute the `schema.sql` file in pgAdmin Query Tool.

### 3. Install Dependency

```bash
pip install psycopg2-binary
```

### 4. Configure Database

Update `db_config.py` with your PostgreSQL credentials.

### 5. Run Project

```bash
python main.py
```

---

## 📋 Demo Flow

1. Add Movie
2. View Movies
3. Add Show
4. View Shows
5. Register Customer
6. Book Ticket
7. View Booking History
8. Cancel Ticket
9. View Reports

---

## 🚀 Future Enhancements

- Online Payment Gateway
- Admin Login
- Customer Login
- Multiple Theatre Support
- Email/SMS Notification
- GUI using Tkinter or Django/Flask

---

## 👨‍💻 Developed By

Name: Ghanisht Sobti

Course: B.Tech (Computer Science)

Project: Movie Ticket Booking System

Technology: Python + PostgreSQL