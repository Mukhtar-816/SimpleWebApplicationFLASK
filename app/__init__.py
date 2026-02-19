from flask import Flask
from app.config.config import Config
from app.extensions import db, ma, jwt
from app.routes.health import main as health_blueprint
from app.routes.auth_routes import auth_bp
from app.routes.post_routes import post_bp
from app.routes.admin_routes import admin_bp
from app.routes.frontend_routes import frontend_bp

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Ensure secret key for sessions
    app.secret_key = app.config.get('SECRET_KEY', 'default-session-secret')

    # Initialize extensions
    db.init_app(app)
    ma.init_app(app)
    jwt.init_app(app)

    # Register blueprints
    app.register_blueprint(health_blueprint, url_prefix="/health")
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(post_bp, url_prefix="/posts")
    app.register_blueprint(admin_bp, url_prefix="/admin")
    app.register_blueprint(frontend_bp, url_prefix="/")

    with app.app_context():
        from app.models.user import User
        from app.models.post import Post
        db.create_all()

    return app