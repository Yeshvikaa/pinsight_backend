from flask import Flask
from .config import Config
from .extensions import db, jwt, migrate, ma, cors

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(app)

    with app.app_context():
        from .routes import auth_routes, question_routes, video_routes, result_routes
        app.register_blueprint(auth_routes.bp)
        app.register_blueprint(question_routes.bp)
        app.register_blueprint(video_routes.bp)
        app.register_blueprint(result_routes.bp)

        db.create_all()
        # Seed admin if needed
        from .models.user import User
        if not User.query.filter_by(email='admin@pinsight.com').first():
            from werkzeug.security import generate_password_hash
            admin = User(
                name='Admin',
                email='admin@pinsight.com',
                password=generate_password_hash('admin123'),
                role='admin'
            )
            db.session.add(admin)
            db.session.commit()

    return app
