from flask import Flask
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager

db = SQLAlchemy()
migrate = Migrate()
login = LoginManager()
login.login_view = 'auth.login'

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    login.init_app(app)

    # Register blueprints/routes
    # We'll use a simple import for now, but Blueprint is better for scaling
    from app import models
    # Since we are not using blueprints yet for simplicity in this MVP, 
    # we need to make sure routes are imported to be registered with the app context.
    # However, circular import is an issue here if we just import routes.
    # The common pattern without blueprints is to import routes at the end of create_app or in __init__.py 
    # but use 'app' instance. Since we use a factory, we must use Blueprints or register routes with the app.
    
    # Let's switch to Blueprint for cleaner architecture immediately.
    from app.main import bp as main_bp
    app.register_blueprint(main_bp)

    from app.auth import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')

    return app
