import sqlite3
import psycopg2

# -----------------------
# CONNECT SQLITE
# -----------------------
sqlite_conn = sqlite3.connect("instance/ecommerce.sqlite3")
sqlite_cursor = sqlite_conn.cursor()

# -----------------------
# CONNECT POSTGRESQL
# -----------------------
pg_conn = psycopg2.connect(
    database="ecommerce_db",
    user="postgres",
    password="Rohit",
    host="localhost",
    port="5432"
)

pg_cursor = pg_conn.cursor()

# -----------------------
# MIGRATE CUSTOMER
# -----------------------
sqlite_cursor.execute("SELECT id, email, username, password_hash FROM customer")
customers = sqlite_cursor.fetchall()

for c in customers:
    pg_cursor.execute(
        """
        INSERT INTO customer (id, email, username, password_hash)
        VALUES (%s,%s,%s,%s)
        """,
        c
    )

print("Customer table migrated")


# -----------------------
# MIGRATE PRODUCT
# -----------------------
sqlite_cursor.execute("""
SELECT id, product_name, product_description, current_price,
previous_price, in_stock, product_picture, flash_sale, rating
FROM product
""")

products = sqlite_cursor.fetchall()

for p in products:
    flash_sale_bool = bool(p[7])   # convert 0/1 → False/True

    pg_cursor.execute(
        """
        INSERT INTO product (
        id, product_name, product_description, current_price,
        previous_price, in_stock, product_picture, flash_sale, rating
        )
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """,
        (
            p[0],
            p[1],
            p[2],
            p[3],
            p[4],
            p[5],
            p[6],
            flash_sale_bool,
            p[8]
        )
    )


print("Product table migrated")


# -----------------------
# MIGRATE CART
# -----------------------
sqlite_cursor.execute("SELECT id, quantity, customer_link, product_link FROM cart")
carts = sqlite_cursor.fetchall()

for cart in carts:
    pg_cursor.execute(
        """
        INSERT INTO cart (id, quantity, customer_link, product_link)
        VALUES (%s,%s,%s,%s)
        """,
        cart
    )

print("Cart table migrated")


# -----------------------
# MIGRATE ORDERS
# -----------------------
sqlite_cursor.execute("""
SELECT id, quantity, price, status, payment_id, customer_link, product_link
FROM orders
""")

orders = sqlite_cursor.fetchall()

for o in orders:
    pg_cursor.execute(
        """
        INSERT INTO orders (
        id, quantity, price, status, payment_id, customer_link, product_link
        )
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """,
        o
    )

print("Orders table migrated")


# -----------------------
# SAVE CHANGES
# -----------------------
pg_conn.commit()

sqlite_conn.close()
pg_conn.close()

print("✅ ALL DATA MIGRATED SUCCESSFULLY")
