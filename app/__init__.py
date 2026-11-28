
from pathlib import Path

from flask import Flask, jsonify
from config import Config
from app.extensions import db, migrate, login_manager, csrf


def create_app(config_class=Config):
    app = Flask(__name__)

    app.config.from_object(config_class)

    # Ensure the database directory exists
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)

    # Authentication configuration
    login_manager.login_view = "auth.login"
    login_manager.login_message_category = "info"

    # Application health check
    @app.route("/health")
    def health():
        return jsonify({
            "status": "success",
            "application": "BizPilot AI",
            "message": "Application is running"
        })

    return app
