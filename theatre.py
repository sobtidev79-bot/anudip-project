"""
Theatre class - ye 'manager' class hai jo Movie, Show, Seat, Booking sabko
manage karti hai aur PostgreSQL ke saath saari queries yahi handle karta hai.
"""

from db_config import get_connection


class Theatre:

    def __init__(self):
        self.conn = get_connection()

    # ================= MOVIE OPERATIONS =================

    def add_movie(self, title, genre, duration_minutes, language):
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO movies (title, genre, duration_minutes, language) "
            "VALUES (%s, %s, %s, %s) RETURNING movie_id",
            (title, genre, duration_minutes, language)
        )
        movie_id = cur.fetchone()[0]
        self.conn.commit()
        cur.close()
        print(f"✅ Movie added successfully! Movie ID: {movie_id}")
        return movie_id

    def view_movies(self):
        cur = self.conn.cursor()
        cur.execute("SELECT movie_id, title, genre, duration_minutes, language FROM movies")
        rows = cur.fetchall()
        cur.close()

        if not rows:
            print("Koi movie available nahi hai.")
            return

        print("\n--- Movies List ---")
        for r in rows:
            print(f"[{r[0]}] {r[1]} | Genre: {r[2]} | Duration: {r[3]} min | Language: {r[4]}")

    # ================= SHOW OPERATIONS =================

    def add_show(self, movie_id, screen_no, show_time, ticket_price, total_seats=30):
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO shows (movie_id, screen_no, show_time, ticket_price) "
            "VALUES (%s, %s, %s, %s) RETURNING show_id",
            (movie_id, screen_no, show_time, ticket_price)
        )
        show_id = cur.fetchone()[0]

        # Show create hote hi uske seats bhi auto-generate ho jayenge (e.g. A1, A2, ... )
        for i in range(1, total_seats + 1):
            row_letter = chr(65 + (i - 1) // 10)   # A, B, C ...
            seat_number = f"{row_letter}{((i - 1) % 10) + 1}"
            cur.execute(
                "INSERT INTO seats (show_id, seat_number, is_booked) VALUES (%s, %s, FALSE)",
                (show_id, seat_number)
            )

        self.conn.commit()
        cur.close()
        print(f"✅ Show added successfully! Show ID: {show_id} ({total_seats} seats created)")
        return show_id

    def view_shows(self, movie_id=None):
        cur = self.conn.cursor()
        if movie_id:
            cur.execute(
                "SELECT s.show_id, m.title, s.screen_no, s.show_time, s.ticket_price "
                "FROM shows s JOIN movies m ON s.movie_id = m.movie_id "
                "WHERE s.movie_id = %s", (movie_id,)
            )
        else:
            cur.execute(
                "SELECT s.show_id, m.title, s.screen_no, s.show_time, s.ticket_price "
                "FROM shows s JOIN movies m ON s.movie_id = m.movie_id"
            )
        rows = cur.fetchall()
        cur.close()

        if not rows:
            print("Koi show available nahi hai.")
            return

        print("\n--- Shows List ---")
        for r in rows:
            print(f"[Show {r[0]}] {r[1]} | Screen {r[2]} | {r[3]} | Rs.{r[4]}")

    # ================= SEAT OPERATIONS =================

    def view_available_seats(self, show_id):
        cur = self.conn.cursor()
        cur.execute(
            "SELECT seat_id, seat_number FROM seats "
            "WHERE show_id = %s AND is_booked = FALSE ORDER BY seat_number",
            (show_id,)
        )
        rows = cur.fetchall()
        cur.close()

        if not rows:
            print("Is show mein koi seat available nahi hai.")
            return []

        print("\n--- Available Seats ---")
        for r in rows:
            print(f"Seat ID: {r[0]} | Seat Number: {r[1]}")
        return rows

    # ================= CUSTOMER OPERATIONS =================

    def add_customer(self, name, email, phone):
        cur = self.conn.cursor()
        # Pehle check karo customer already exist toh nahi karta (email se)
        cur.execute("SELECT customer_id FROM customers WHERE email = %s", (email,))
        existing = cur.fetchone()
        if existing:
            cur.close()
            print("ℹ️ Customer already registered hai, same ID use ho raha hai.")
            return existing[0]

        cur.execute(
            "INSERT INTO customers (name, email, phone) VALUES (%s, %s, %s) RETURNING customer_id",
            (name, email, phone)
        )
        customer_id = cur.fetchone()[0]
        self.conn.commit()
        cur.close()
        print(f"✅ Customer registered! Customer ID: {customer_id}")
        return customer_id

    # ================= BOOKING OPERATIONS (Core Logic) =================

    def book_ticket(self, customer_id, show_id, seat_id):
        cur = self.conn.cursor()

        # Step 1: Check karo seat abhi bhi available hai ya nahi (double-booking avoid karne ke liye)
        cur.execute("SELECT is_booked FROM seats WHERE seat_id = %s AND show_id = %s", (seat_id, show_id))
        result = cur.fetchone()

        if not result:
            print("❌ Ye seat is show ke liye exist nahi karti.")
            cur.close()
            return None

        if result[0]:  # is_booked == True
            print("❌ Sorry, ye seat already book ho chuki hai. Doosri seat try karo.")
            cur.close()
            return None

        # Step 2: Ticket price nikalo
        cur.execute("SELECT ticket_price FROM shows WHERE show_id = %s", (show_id,))
        ticket_price = cur.fetchone()[0]

        # Step 3: Booking insert karo
        cur.execute(
            "INSERT INTO bookings (customer_id, show_id, seat_id, amount_paid, status) "
            "VALUES (%s, %s, %s, %s, 'confirmed') RETURNING booking_id",
            (customer_id, show_id, seat_id, ticket_price)
        )
        booking_id = cur.fetchone()[0]

        # Step 4: Seat ko booked mark karo
        cur.execute("UPDATE seats SET is_booked = TRUE WHERE seat_id = %s", (seat_id,))

        self.conn.commit()
        cur.close()
        print(f"\n🎟️  Booking Confirmed! Booking ID: {booking_id} | Amount Paid: Rs.{ticket_price}")
        return booking_id

    def cancel_ticket(self, booking_id):
        cur = self.conn.cursor()

        cur.execute("SELECT seat_id, status FROM bookings WHERE booking_id = %s", (booking_id,))
        result = cur.fetchone()

        if not result:
            print("❌ Ye booking ID exist nahi karti.")
            cur.close()
            return

        seat_id, status = result
        if status == "cancelled":
            print("ℹ️ Ye booking pehle se hi cancelled hai.")
            cur.close()
            return

        # Booking cancel karo
        cur.execute("UPDATE bookings SET status = 'cancelled' WHERE booking_id = %s", (booking_id,))
        # Seat wapas available karo
        cur.execute("UPDATE seats SET is_booked = FALSE WHERE seat_id = %s", (seat_id,))

        self.conn.commit()
        cur.close()
        print(f"✅ Booking {booking_id} cancel ho gayi. Seat wapas available hai.")

    def view_booking_history(self, customer_id):
        cur = self.conn.cursor()
        cur.execute(
            "SELECT b.booking_id, m.title, s.show_time, se.seat_number, b.amount_paid, b.status "
            "FROM bookings b "
            "JOIN shows s ON b.show_id = s.show_id "
            "JOIN movies m ON s.movie_id = m.movie_id "
            "JOIN seats se ON b.seat_id = se.seat_id "
            "WHERE b.customer_id = %s ORDER BY b.booking_time DESC",
            (customer_id,)
        )
        rows = cur.fetchall()
        cur.close()

        if not rows:
            print("Koi booking history nahi mili.")
            return

        print("\n--- Booking History ---")
        for r in rows:
            print(f"Booking[{r[0]}] {r[1]} | {r[2]} | Seat: {r[3]} | Rs.{r[4]} | Status: {r[5]}")

    # ================= REPORTS (SQL Aggregates) =================

    def most_booked_movies(self):
        cur = self.conn.cursor()
        cur.execute(
            "SELECT m.title, COUNT(b.booking_id) AS total_bookings "
            "FROM bookings b "
            "JOIN shows s ON b.show_id = s.show_id "
            "JOIN movies m ON s.movie_id = m.movie_id "
            "WHERE b.status = 'confirmed' "
            "GROUP BY m.title "
            "ORDER BY total_bookings DESC"
        )
        rows = cur.fetchall()
        cur.close()

        print("\n--- Most Booked Movies ---")
        for r in rows:
            print(f"{r[0]} : {r[1]} bookings")

    def revenue_report(self):
        cur = self.conn.cursor()
        cur.execute(
            "SELECT m.title, SUM(b.amount_paid) AS revenue "
            "FROM bookings b "
            "JOIN shows s ON b.show_id = s.show_id "
            "JOIN movies m ON s.movie_id = m.movie_id "
            "WHERE b.status = 'confirmed' "
            "GROUP BY m.title "
            "ORDER BY revenue DESC"
        )
        rows = cur.fetchall()
        cur.close()

        print("\n--- Revenue Report ---")
        total = 0
        for r in rows:
            print(f"{r[0]} : Rs.{r[1]}")
            total += r[1]
        print(f"\nTotal Revenue: Rs.{total}")

    def occupancy_report(self, show_id):
        cur = self.conn.cursor()
        cur.execute("SELECT COUNT(*) FROM seats WHERE show_id = %s", (show_id,))
        total_seats = cur.fetchone()[0]

        cur.execute("SELECT COUNT(*) FROM seats WHERE show_id = %s AND is_booked = TRUE", (show_id,))
        booked_seats = cur.fetchone()[0]
        cur.close()

        if total_seats == 0:
            print("Is show ke liye seats nahi mili.")
            return

        occupancy = (booked_seats / total_seats) * 100
        print(f"\nShow {show_id} Occupancy: {booked_seats}/{total_seats} seats ({occupancy:.2f}%)")

    def close(self):
        if self.conn:
            self.conn.close()