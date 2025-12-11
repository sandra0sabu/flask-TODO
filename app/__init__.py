import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'

def create_app(test_config=None):
    app = Flask(__name__, static_folder='static', template_folder='templates')
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret')
    # default sqlite file in project root
    if test_config:
        app.config['SQLALCHEMY_DATABASE_URI'] = test_config.get('SQLALCHEMY_DATABASE_URI')
    else:
        app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', f"sqlite:///{os.path.join(os.getcwd(), 'db.sqlite')}")
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    login_manager.init_app(app)

    from .auth import auth_bp
    from .todos import todos_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(todos_bp)

    with app.app_context():
        db.create_all()

    return app