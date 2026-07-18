
import psycopg2


DB_CONFIG = {
    "host": "localhost",
    "port": "5432",
    "database": "movie_booking_db",   
    "user": "postgres",               
    "password": "your_password_here"    
}


def get_connection():
    """
    PostgreSQL se connection return karta hai.
    Har file mein isi function ko call karke connection lenge.
    """
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except Exception as e:
        print(f"❌ Database se connect nahi ho paya: {e}")
        return None
