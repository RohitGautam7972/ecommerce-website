import os 
import sys 
from dotenv import load_dotenv
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate 

db = SQLAlchemy()
migrate = Migrate()

def create_database():
    db.create_all()
    print('Database Created')


def create_app():
    load_dotenv()
    app = Flask(__name__)

    # Secret Key
    app.config['SECRET_KEY'] = os.getenv("SECRET_KEY")

    # ✅ DATABASE FIX FOR RENDER
    db_url = os.getenv("DATABASE_URL")

    if db_url and db_url.startswith("postgres://"):
        db_url = db_url.replace("postgres://", "postgresql://", 1)

    app.config['SQLALCHEMY_DATABASE_URI'] = db_url
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    # Initialize migration
    migrate.init_app(app, db)

    @app.errorhandler(404)
    def page_not_found(error):
        return render_template('404.html')

    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    from .models import Customer, Cart, Product, Order

    @login_manager.user_loader
    def load_user(id):
        return Customer.query.get(int(id))

    from .views import views
    from .auth import auth

    app.register_blueprint(views, url_prefix='/') 
    app.register_blueprint(auth, url_prefix='/') 

    return app
