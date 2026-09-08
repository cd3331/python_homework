# sql_intro.py
# Assignment 9: Introduction to Databases and SQL
#
# Task 1: connect to a new SQLite database and close cleanly.
# Task 2: define the database structure.
# Task 3: populate the tables, with exception handling and no duplicates.
# Task 4: query the data.

import sqlite3


# --- Task 3: add-functions, one per table ---

def add_publisher(cursor, name):
    try:
        cursor.execute(
            "INSERT INTO publishers (name) VALUES (?)", (name,)
        )
    except sqlite3.IntegrityError:
        print(f"Publisher '{name}' is already in the database.")


def add_magazine(cursor, name, publisher_name):
    cursor.execute(
        "SELECT publisher_id FROM publishers WHERE name = ?", (publisher_name,)
    )
    row = cursor.fetchone()
    if row is None:
        print(f"No publisher named '{publisher_name}'; cannot add magazine '{name}'.")
        return
    publisher_id = row[0]
    try:
        cursor.execute(
            "INSERT INTO magazines (name, publisher_id) VALUES (?, ?)",
            (name, publisher_id),
        )
    except sqlite3.IntegrityError:
        print(f"Magazine '{name}' is already in the database.")


def add_subscriber(cursor, name, address):
    cursor.execute(
        "SELECT subscriber_id FROM subscribers WHERE name = ? AND address = ?",
        (name, address),
    )
    if cursor.fetchone() is not None:
        print(f"Subscriber '{name}' at '{address}' is already in the database.")
        return
    cursor.execute(
        "INSERT INTO subscribers (name, address) VALUES (?, ?)", (name, address)
    )


def add_subscription(cursor, subscriber_name, address, magazine_name, expiration_date):
    cursor.execute(
        "SELECT subscriber_id FROM subscribers WHERE name = ? AND address = ?",
        (subscriber_name, address),
    )
    sub_row = cursor.fetchone()
    if sub_row is None:
        print(f"No subscriber '{subscriber_name}' at '{address}'.")
        return
    subscriber_id = sub_row[0]

    cursor.execute(
        "SELECT magazine_id FROM magazines WHERE name = ?", (magazine_name,)
    )
    mag_row = cursor.fetchone()
    if mag_row is None:
        print(f"No magazine named '{magazine_name}'.")
        return
    magazine_id = mag_row[0]

    cursor.execute(
        "SELECT subscription_id FROM subscriptions WHERE subscriber_id = ? AND magazine_id = ?",
        (subscriber_id, magazine_id),
    )
    if cursor.fetchone() is not None:
        print(f"'{subscriber_name}' is already subscribed to '{magazine_name}'.")
        return

    cursor.execute(
        "INSERT INTO subscriptions (subscriber_id, magazine_id, expiration_date) VALUES (?, ?, ?)",
        (subscriber_id, magazine_id, expiration_date),
    )


try:
    with sqlite3.connect("../db/magazines.db") as conn:
        conn.execute("PRAGMA foreign_keys = 1")
        print("Database created and connected successfully.")

        cursor = conn.cursor()

        # --- Task 2: define the database structure ---

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS publishers (
            publisher_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS magazines (
            magazine_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE,
            publisher_id INTEGER NOT NULL,
            FOREIGN KEY (publisher_id) REFERENCES publishers (publisher_id)
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscribers (
            subscriber_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            address TEXT NOT NULL
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscriptions (
            subscription_id INTEGER PRIMARY KEY,
            subscriber_id INTEGER NOT NULL,
            magazine_id INTEGER NOT NULL,
            expiration_date TEXT NOT NULL,
            FOREIGN KEY (subscriber_id) REFERENCES subscribers (subscriber_id),
            FOREIGN KEY (magazine_id) REFERENCES magazines (magazine_id)
        )
        """)

        print("Tables created successfully.")

        # --- Task 3: populate the tables (at least 3 each) ---

        add_publisher(cursor, "Conde Nast")
        add_publisher(cursor, "Hearst")
        add_publisher(cursor, "Meredith")

        add_magazine(cursor, "Vogue", "Conde Nast")
        add_magazine(cursor, "Wired", "Conde Nast")
        add_magazine(cursor, "Cosmopolitan", "Hearst")
        add_magazine(cursor, "Better Homes and Gardens", "Meredith")

        add_subscriber(cursor, "Chandra Dunn", "123 Main St, Cambridge MA")
        add_subscriber(cursor, "Alex Rivera", "45 Oak Ave, Boston MA")
        add_subscriber(cursor, "Jordan Lee", "78 Pine Rd, Somerville MA")

        add_subscription(cursor, "Chandra Dunn", "123 Main St, Cambridge MA", "Wired", "2027-01-31")
        add_subscription(cursor, "Chandra Dunn", "123 Main St, Cambridge MA", "Vogue", "2026-12-31")
        add_subscription(cursor, "Alex Rivera", "45 Oak Ave, Boston MA", "Cosmopolitan", "2027-06-30")
        add_subscription(cursor, "Jordan Lee", "78 Pine Rd, Somerville MA", "Wired", "2027-03-15")

        conn.commit()
        print("Sample data inserted successfully.")

        # --- Task 4: queries ---

        print("\nAll subscribers:")
        cursor.execute("SELECT * FROM subscribers")
        for row in cursor.fetchall():
            print(row)

        print("\nAll magazines, sorted by name:")
        cursor.execute("SELECT * FROM magazines ORDER BY name")
        for row in cursor.fetchall():
            print(row)

        print("\nMagazines published by Conde Nast:")
        cursor.execute("""
            SELECT magazines.name, publishers.name
            FROM magazines
            JOIN publishers ON magazines.publisher_id = publishers.publisher_id
            WHERE publishers.name = ?
        """, ("Conde Nast",))
        for row in cursor.fetchall():
            print(row)

except sqlite3.Error as e:
    print(f"Database error: {type(e).__name__} {e}")
finally:
    conn.close()
