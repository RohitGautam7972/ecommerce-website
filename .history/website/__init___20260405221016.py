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
    #app.config['SECRET_KEY'] = 'ecommerce-website'
    app.config['SECRET_KEY'] = os.getenv("SECRET_KEY")
    basedir = os.path.abspath(os.path.dirname(__file__))
    #app.config['SQLALCHEMY_DATABASE_URI'] = "postgresql://postgres:1234@127.0.0.1:5432/ecommerce_db"
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv("DATABASE_URL")

    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    
    db.init_app(app)

    # Initialize migration
    migrate = Migrate(app, db)   # ADD THIS
     

    @app.errorhandler(404)
    def page_not_found(error):
        return render_template('404.html')

    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    @login_manager.user_loader
    def load_user(id):
        return Customer.query.get(int(id))

    from .views import views
    from .auth import auth
    from .models import Customer, Cart, Product, Order

    app.register_blueprint(views, url_prefix='/') 
    app.register_blueprint(auth, url_prefix='/') 

    # with app.app_context():
    #     create_database()

    return app

