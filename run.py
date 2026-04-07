# run.py
from flask import Flask
from app.extensions import db, jwt, migrate, cors
from app.routes.auth_routes import bp as auth_bp
from app.routes.question_routes import bp as question_bp
from app.routes.video_routes import bp as video_bp
from app.routes.result_routes import bp as result_bp

def create_app():
    app = Flask(__name__)
    
    # --- Config ---
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'  # or your DB
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JWT_SECRET_KEY'] = 'your-secret-key'  # change this in prod

    # --- Initialize extensions ---
    db.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(app)

    # --- Register blueprints ---
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(question_bp, url_prefix='/api/auth')
    app.register_blueprint(video_bp, url_prefix='/api/auth')
    app.register_blueprint(result_bp, url_prefix='/api/auth')

    # --- Create tables on first run ---
    with app.app_context():
        db.create_all()

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0')