from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_mail import Mail
from flask_migrate import Migrate
from config import config

# Initialize extensions
db = SQLAlchemy()
login_manager = LoginManager()
mail = Mail()
migrate = Migrate()

def create_app(config_name='default'):
    """Application factory pattern"""
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    # Initialize extensions with app
    db.init_app(app)
    login_manager.init_app(app)
    mail.init_app(app)
    migrate.init_app(app, db)

    # Configure login manager
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'info'

    # Import and register blueprints
    from app.routes import auth, main, audits, findings, auditors, settings
    app.register_blueprint(auth.bp)
    app.register_blueprint(main.bp)
    app.register_blueprint(audits.bp)
    app.register_blueprint(findings.bp)
    app.register_blueprint(auditors.bp)
    app.register_blueprint(settings.bp)

    # User loader callback
    @login_manager.user_loader
    def load_user(user_id):
        from app.models import Employee
        return Employee.query.get(int(user_id))

    # Create database tables and default data
    with app.app_context():
        db.create_all()
        from app.utils.init_db import init_database
        init_database()

    return app
