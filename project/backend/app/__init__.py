from flask import Flask, jsonify
from flask_cors import CORS
from app.config.settings import get_config
from app.routes.auth_routes import auth_bp
from app.routes.task_routes import task_bp
from app.routes.admin_routes import admin_bp


def create_app():
    app = Flask(__name__)
    config = get_config()
    app.config.from_object(config)

    CORS(app, resources={r"/api/*": {"origins": "*"}})

    app.register_blueprint(auth_bp, url_prefix="/api/v1/auth")
    app.register_blueprint(task_bp, url_prefix="/api/v1/tasks")
    app.register_blueprint(admin_bp, url_prefix="/api/v1/admin")

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"success": False, "message": "Resource not found"}), 404

    @app.errorhandler(405)
    def method_not_allowed(e):
        return jsonify({"success": False, "message": "Method not allowed"}), 405

    @app.errorhandler(500)
    def internal_error(e):
        return jsonify({"success": False, "message": "Internal server error"}), 500

    @app.route("/api/v1/health", methods=["GET"])
    def health():
        return jsonify({"success": True, "message": "TaskFlow API is running"}), 200

    return app
