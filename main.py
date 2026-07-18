"""
Movie Ticket Booking System
Main program - isi file ko run karna hai: python main.py
"""

from theatre import Theatre
from models import Customer


def print_menu():
    print("\n===== MOVIE TICKET BOOKING SYSTEM =====")
    print("1. Add Movie")
    print("2. Add Show")
    print("3. View Movies")
    print("4. View Shows")
    print("5. Register Customer")
    print("6. Book Ticket")
    print("7. Cancel Ticket")
    print("8. View Booking History")
    print("9. Reports")
    print("0. Exit")


def reports_menu(theatre):
    print("\n--- Reports ---")
    print("1. Most Booked Movies")
    print("2. Revenue Report")
    print("3. Occupancy Report (for a show)")
    choice = input("Choose report: ")

    if choice == "1":
        theatre.most_booked_movies()
    elif choice == "2":
        theatre.revenue_report()
    elif choice == "3":
        show_id = int(input("Enter Show ID: "))
        theatre.occupancy_report(show_id)
    else:
        print("Galat choice.")


def main():
    theatre = Theatre()

    if theatre.conn is None:
        print("Database connect nahi ho paya. db_config.py mein settings check karo.")
        return

    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            title = input("Movie title: ")
            genre = input("Genre: ")
            duration = int(input("Duration (minutes): "))
            language = input("Language: ")
            theatre.add_movie(title, genre, duration, language)

        elif choice == "2":
            theatre.view_movies()
            movie_id = int(input("Movie ID jiska show add karna hai: "))
            screen_no = int(input("Screen number: "))
            show_time = input("Show time (YYYY-MM-DD HH:MM): ")
            price = float(input("Ticket price: "))
            total_seats = int(input("Total seats (default 30, enter 0 for default): ") or 0)
            if total_seats <= 0:
                total_seats = 30
            theatre.add_show(movie_id, screen_no, show_time, price, total_seats)

        elif choice == "3":
            theatre.view_movies()

        elif choice == "4":
            theatre.view_shows()

        elif choice == "5":
            name = input("Customer name: ")
            email = input("Email: ")
            phone = input("Phone: ")
            customer = Customer(name, email, phone)   # OOP object banaya
            theatre.add_customer(customer.name, customer.email, customer.phone)

        elif choice == "6":
            email = input("Apna email do: ")

            cur = theatre.conn.cursor()
            cur.execute("SELECT customer_id FROM customers WHERE email = %s", (email,))
            row = cur.fetchone()
            cur.close()

            if row:
                customer_id = row[0]
                print("Existing customer mil gaya.")
            else:
                print("Naya customer register karna padega.")
                name = input("Naam: ")
                phone = input("Phone: ")
                customer_id = theatre.add_customer(name, email, phone)

            theatre.view_shows()
            show_id = int(input("Show ID choose karo: "))
            theatre.view_available_seats(show_id)
            seat_id = int(input("Seat ID choose karo: "))

            theatre.book_ticket(customer_id, show_id, seat_id)

        elif choice == "7":
            booking_id = int(input("Booking ID jo cancel karni hai: "))
            theatre.cancel_ticket(booking_id)

        elif choice == "8":
            customer_id = int(input("Customer ID: "))
            theatre.view_booking_history(customer_id)

        elif choice == "9":
            reports_menu(theatre)

        elif choice == "0":
            print("Dhanyavaad! Program band ho raha hai...")
            theatre.close()
            break

        else:
            print("Galat choice, dobara try karo.")


if __name__ == "__main__":
    main()