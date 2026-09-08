# sql_intro_2.py
# Assignment 9, Task 5: use pandas to summarize order data from lesson.db.

import sqlite3
import pandas as pd

try:
    with sqlite3.connect("../db/lesson.db") as conn:
        # Read line items joined with products into a DataFrame.
        sql = """
            SELECT line_items.line_item_id,
                   line_items.quantity,
                   line_items.product_id,
                   products.product_name,
                   products.price
            FROM line_items
            JOIN products ON line_items.product_id = products.product_id
        """
        df = pd.read_sql_query(sql, conn)

        print("First 5 rows of the joined data:")
        print(df.head())

        # Add a total column: quantity * price
        df["total"] = df["quantity"] * df["price"]
        print("\nWith total column:")
        print(df.head())

        # Group by product_id: count line items, sum totals, keep product name
        summary = df.groupby("product_id").agg(
            {
                "line_item_id": "count",
                "total": "sum",
                "product_name": "first",
            }
        )
        print("\nGrouped summary:")
        print(summary.head())

        # Sort by product_name
        summary = summary.sort_values("product_name")

        # Write to order_summary.csv in the assignment9 directory
        summary.to_csv("order_summary.csv")
        print("\nWrote order_summary.csv")

except sqlite3.Error as e:
    print(f"Database error: {type(e).__name__} {e}")
