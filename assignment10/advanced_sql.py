# advanced_sql.py
# Assignment 10: Advanced SQL and Database Integration

import sqlite3

try:
    with sqlite3.connect("../db/lesson.db") as conn:
        conn.execute("PRAGMA foreign_keys = 1")
        cursor = conn.cursor()

        # --- Task 1: total price of the first 5 orders ---
        print("Task 1: total price of the first 5 orders")
        cursor.execute("""
            SELECT o.order_id, SUM(p.price * li.quantity) AS total_price
            FROM orders o
            JOIN line_items li ON o.order_id = li.order_id
            JOIN products p ON li.product_id = p.product_id
            GROUP BY o.order_id
            ORDER BY o.order_id
            LIMIT 5
        """)
        for row in cursor.fetchall():
            print(f"  Order {row[0]}: {row[1]:.2f}")

        # --- Task 2: average order total per customer (subquery) ---
        print("\nTask 2: average order total per customer")
        cursor.execute("""
            SELECT c.customer_name, AVG(sub.total_price) AS average_total_price
            FROM customers c
            LEFT JOIN (
                SELECT o.customer_id AS customer_id_b,
                       SUM(p.price * li.quantity) AS total_price
                FROM orders o
                JOIN line_items li ON o.order_id = li.order_id
                JOIN products p ON li.product_id = p.product_id
                GROUP BY o.order_id
            ) AS sub ON c.customer_id = sub.customer_id_b
            GROUP BY c.customer_id
            ORDER BY c.customer_name
        """)
        for row in cursor.fetchall():
            avg = f"{row[1]:.2f}" if row[1] is not None else "no orders"
            print(f"  {row[0]}: {avg}")

        # --- Task 3: insert transaction ---
        # New order for 'Perez and Sons', created by Miranda Harris,
        # 10 of each of the 5 least expensive products, all in one
        # transaction, then list the resulting line items.
        print("\nTask 3: create order for Perez and Sons")

        cursor.execute(
            "SELECT customer_id FROM customers WHERE customer_name = ?",
            ("Perez and Sons",),
        )
        customer_id = cursor.fetchone()[0]

        cursor.execute(
            "SELECT employee_id FROM employees WHERE first_name = ? AND last_name = ?",
            ("Miranda", "Harris"),
        )
        employee_id = cursor.fetchone()[0]

        cursor.execute(
            "SELECT product_id FROM products ORDER BY price ASC LIMIT 5"
        )
        cheapest_product_ids = [r[0] for r in cursor.fetchall()]

        try:
            # Create the order and get its new order_id via RETURNING
            cursor.execute(
                "INSERT INTO orders (customer_id, employee_id, date) "
                "VALUES (?, ?, date('now')) RETURNING order_id",
                (customer_id, employee_id),
            )
            new_order_id = cursor.fetchone()[0]

            # One line item per cheapest product, quantity 10
            for pid in cheapest_product_ids:
                cursor.execute(
                    "INSERT INTO line_items (order_id, product_id, quantity) "
                    "VALUES (?, ?, ?)",
                    (new_order_id, pid, 10),
                )

            conn.commit()  # commit the whole transaction
            print(f"  Created order {new_order_id} with 5 line items.")
        except Exception as e:
            conn.rollback()
            print(f"  Transaction failed, rolled back: {type(e).__name__} {e}")
            raise

        # Show the line items for the new order
        cursor.execute("""
            SELECT li.line_item_id, li.quantity, p.product_name
            FROM line_items li
            JOIN products p ON li.product_id = p.product_id
            WHERE li.order_id = ?
        """, (new_order_id,))
        for row in cursor.fetchall():
            print(f"  line_item {row[0]}: {row[1]} x {row[2]}")

        # --- Task 4: employees with more than 5 orders (HAVING) ---
        print("\nTask 4: employees with more than 5 orders")
        cursor.execute("""
            SELECT e.employee_id, e.first_name, e.last_name,
                   COUNT(o.order_id) AS order_count
            FROM employees e
            JOIN orders o ON e.employee_id = o.employee_id
            GROUP BY e.employee_id
            HAVING COUNT(o.order_id) > 5
            ORDER BY order_count DESC
        """)
        for row in cursor.fetchall():
            print(f"  {row[0]} {row[1]} {row[2]}: {row[3]} orders")

except sqlite3.Error as e:
    print(f"Database error: {type(e).__name__} {e}")
finally:
    conn.close()
