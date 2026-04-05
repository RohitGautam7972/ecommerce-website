from website import create_app, db
from website.models import Product
import sqlite3

app = create_app()

with app.app_context():

    # Connect to old SQLite database
    sqlite_conn = sqlite3.connect("instance/ecommerce.sqlite3")
    sqlite_cursor = sqlite_conn.cursor()

    sqlite_cursor.execute("SELECT * FROM product")
    products = sqlite_cursor.fetchall()

    for p in products:
        product = Product(
            id=p[0],
            product_name=p[1],
            product_description=p[2],
            current_price=p[3],
            in_stock=p[4],
            product_picture=p[5]
        )

        db.session.add(product)

    db.session.commit()

    print("All products migrated successfully!")
