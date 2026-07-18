-- ============================================
-- Movie Ticket Booking System - Database Schema
-- ============================================

-- Pehle purani tables drop kar dete hain agar exist karti hain (fresh setup ke liye)
DROP TABLE IF EXISTS bookings CASCADE;
DROP TABLE IF EXISTS seats CASCADE;
DROP TABLE IF EXISTS shows CASCADE;
DROP TABLE IF EXISTS movies CASCADE;
DROP TABLE IF EXISTS customers CASCADE;

-- 1. Movies table
CREATE TABLE movies (
    movie_id SERIAL PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    genre VARCHAR(50),
    duration_minutes INT NOT NULL,
    language VARCHAR(50)
);

-- 2. Shows table (ek movie ke multiple shows ho sakte hain)
CREATE TABLE shows (
    show_id SERIAL PRIMARY KEY,
    movie_id INT NOT NULL REFERENCES movies(movie_id) ON DELETE CASCADE,
    screen_no INT NOT NULL,
    show_time TIMESTAMP NOT NULL,
    ticket_price NUMERIC(8,2) NOT NULL
);

-- 3. Seats table (har show ke apne seats honge)
CREATE TABLE seats (
    seat_id SERIAL PRIMARY KEY,
    show_id INT NOT NULL REFERENCES shows(show_id) ON DELETE CASCADE,
    seat_number VARCHAR(10) NOT NULL,
    is_booked BOOLEAN DEFAULT FALSE,
    UNIQUE(show_id, seat_number)   -- ek show mein same seat number repeat nahi ho sakta
);

-- 4. Customers table
CREATE TABLE customers (
    customer_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(15)
);

-- 5. Bookings table (transactions)
CREATE TABLE bookings (
    booking_id SERIAL PRIMARY KEY,
    customer_id INT NOT NULL REFERENCES customers(customer_id) ON DELETE CASCADE,
    show_id INT NOT NULL REFERENCES shows(show_id) ON DELETE CASCADE,
    seat_id INT NOT NULL REFERENCES seats(seat_id) ON DELETE CASCADE,
    booking_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    amount_paid NUMERIC(8,2) NOT NULL,
    status VARCHAR(20) DEFAULT 'confirmed'   -- confirmed / cancelled
);