import sqlite3
import psycopg2

# SQLite connection
sqlite_conn = sqlite3.connect("instance/ecommerce.sqlite3")
sqlite_cursor = sqlite_conn.cursor()

# PostgreSQL connection
pg_conn = psycopg2.connect(
    database="ecommerce_db",
    user="postgres",
    password="1234",
    host="localhost",
    port="5432"
)

pg_cursor = pg_conn.cursor()


# ---- MIGRATE CART TABLE ----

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

# Close connections
sqlite_conn.close()
pg_conn.close()
