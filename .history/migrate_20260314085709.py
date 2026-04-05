import sqlite3
import psycopg2

# connect to sqlite database
sqlite_conn = sqlite3.connect("instance/ecommerce.sqlite3")
sqlite_cursor = sqlite_conn.cursor()

# connect to postgresql
pg_conn = psycopg2.connect(
    database="ecommerce_db",
    user="postgres",
    password="Rohit",
    host="localhost",
    port="5432"
)

pg_cursor = pg_conn.cursor()

# fetch data from sqlite cart table
sqlite_cursor.execute("SELECT id, quantity, customer_link, product_link FROM cart")
rows = sqlite_cursor.fetchall()

for row in rows:
    pg_cursor.execute(
        """
        INSERT INTO cart (id, quantity, customer_link, product_link)
        VALUES (%s, %s, %s, %s)
        """,
        (row[0], row[1], row[2], row[3])
    )

pg_conn.commit()

print("Cart table migrated successfully!")

sqlite_conn.close()
pg_conn.close()
