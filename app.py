from __future__ import annotations

from flask import Flask
from flask_cors import CORS

from config import load_environment
from routes.chat import chat_bp
from routes.inventory import inventory_bp
from routes.stats import stats_bp
from utils.responses import error_response, json_response
from utils.validators import AppError


def create_app() -> Flask:
    load_environment()

    app = Flask(__name__)
    CORS(app)

    app.register_blueprint(inventory_bp)
    app.register_blueprint(stats_bp)
    app.register_blueprint(chat_bp)

    @app.get("/")
    def health_check():
        """Health check endpoint used to verify that the API is running."""
        return json_response({"status": "ok"}, "API is running")

    @app.errorhandler(AppError)
    def handle_app_error(error: AppError):
        return error_response(error.message, error.status_code, error.details)

    @app.errorhandler(404)
    def handle_not_found(_error: Exception):
        return error_response("Resource not found", 404)

    @app.errorhandler(Exception)
    def handle_unexpected_error(error: Exception):
        app.logger.exception("Unhandled exception: %s", error)
        return error_response("Internal server error", 500)

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
