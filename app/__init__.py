
from pathlib import Path

from flask import Flask, jsonify

from config import Config
from app.extensions import db, migrate, login_manager, csrf, oauth
from app.models import User
from app.routes import auth


# Flask-Login user loader
@login_manager.user_loader
def load_user(user_id):
    try:
        return db.session.get(User, int(user_id))
    except (ValueError, TypeError):
        return None


def create_app(config_class=Config):
    app = Flask(__name__)

    # Load application configuration
    app.config.from_object(config_class)

    # Ensure the instance directory exists
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)

    oauth.init_app(app)

    # Register Google OAuth
    oauth.register(
    name="google",
    client_id=app.config.get("GOOGLE_CLIENT_ID"),
    client_secret=app.config.get("GOOGLE_CLIENT_SECRET"),
    server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
    client_kwargs={
        "scope": "openid email profile"
    }
)

    # Authentication configuration
    login_manager.login_view = "auth.register"
    login_manager.login_message_category = "info"

    # Register blueprints
    app.register_blueprint(auth)

    # Health check endpoint
    @app.route("/health")
    def health():
        return jsonify({
            "status": "success",
            "application": "BizPilot AI",
            "message": "Application is running"
        })

    return app
