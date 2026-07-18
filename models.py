"""
Is file mein saari OOP classes hain jo real-world entities ko represent karti hain.
Inheritance: Person -> Customer
"""


# ----------- Base Class (Inheritance ke liye) -----------
class Person:
    """
    Common class - koi bhi 'person' (customer, admin, etc.) ke common
    attributes yaha define honge. Customer isse inherit karega.
    """

    def __init__(self, name, email, phone):
        self.name = name
        self.email = email
        self.phone = phone

    def show_details(self):
        print(f"Name  : {self.name}")
        print(f"Email : {self.email}")
        print(f"Phone : {self.phone}")


# ----------- Customer (Inherits Person) -----------
class Customer(Person):
    """
    Person class ko inherit karke Customer banaya - extra attribute
    customer_id add kiya gaya hai.
    """

    def __init__(self, name, email, phone, customer_id=None):
        super().__init__(name, email, phone)   # parent class ka constructor call
        self.customer_id = customer_id

    def show_details(self):
        print(f"Customer ID : {self.customer_id}")
        super().show_details()   # parent class ka method reuse kiya


# ----------- Movie -----------
class Movie:
    def __init__(self, title, genre, duration_minutes, language, movie_id=None):
        self.movie_id = movie_id
        self.title = title
        self.genre = genre
        self.duration_minutes = duration_minutes
        self.language = language

    def __str__(self):
        return f"[{self.movie_id}] {self.title} ({self.genre}, {self.language}, {self.duration_minutes} min)"


# ----------- Show -----------
class Show:
    def __init__(self, movie_id, screen_no, show_time, ticket_price, show_id=None):
        self.show_id = show_id
        self.movie_id = movie_id
        self.screen_no = screen_no
        self.show_time = show_time
        self.ticket_price = ticket_price

    def __str__(self):
        return f"Show[{self.show_id}] Screen {self.screen_no} at {self.show_time} - Rs.{self.ticket_price}"


# ----------- Seat -----------
class Seat:
    def __init__(self, show_id, seat_number, is_booked=False, seat_id=None):
        self.seat_id = seat_id
        self.show_id = show_id
        self.seat_number = seat_number
        self.is_booked = is_booked

    def __str__(self):
        status = "Booked" if self.is_booked else "Available"
        return f"Seat {self.seat_number} - {status}"


# ----------- Booking -----------
class Booking:
    def __init__(self, customer_id, show_id, seat_id, amount_paid,
                 status="confirmed", booking_id=None, booking_time=None):
        self.booking_id = booking_id
        self.customer_id = customer_id
        self.show_id = show_id
        self.seat_id = seat_id
        self.amount_paid = amount_paid
        self.status = status
        self.booking_time = booking_time

    def __str__(self):
        return f"Booking[{self.booking_id}] Customer:{self.customer_id} Show:{self.show_id} Seat:{self.seat_id} Status:{self.status}"