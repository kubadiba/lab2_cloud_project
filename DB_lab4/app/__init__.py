from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flasgger import Swagger

# Створюємо об'єкт бази даних
db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    Swagger(app)

    # --- НАЛАШТУВАННЯ БАЗИ ДАНИХ (SQLite) ---
    # Це створить файл 'database.db' прямо всередині контейнера.
    # Ніяких паролів і зовнішніх підключень не треба.
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    # --- СТВОРЕННЯ ТАБЛИЦЬ ---
    # Цей блок автоматично створить структуру бази при запуску
    with app.app_context():
        db.create_all()

    # --- ПІДКЛЮЧЕННЯ МАРШРУТІВ (Blueprints) ---
    from app.my_project.auth.route.trainer_route import trainer_bp
    app.register_blueprint(trainer_bp, url_prefix="/api")

    return app