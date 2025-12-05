import os
from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_cors import CORS

db = SQLAlchemy()
jwt = JWTManager()

def create_app():
    app = Flask(__name__, static_folder=None)
    base_dir = os.path.abspath(os.path.dirname(__file__) + "/..")
    db_path = os.path.join(base_dir, 'malariashield.db')
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JWT_SECRET_KEY'] = 'dev-secret-change-me'

    db.init_app(app)
    jwt.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": ["http://localhost:3000","http://127.0.0.1:3000"]}}, supports_credentials=True)

    with app.app_context():
        from .models import User, SymptomEntry, BreedingReport, Article, Volunteer
        db.create_all()

    from .routes.auth_routes import auth_bp
    from .routes.symptom_routes import sym_bp
    from .routes.report_routes import report_bp
    from .routes.article_routes import article_bp
    from .routes.volunteer_routes import volunteer_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(sym_bp, url_prefix='/api/symptoms')
    app.register_blueprint(report_bp, url_prefix='/api/reports')
    app.register_blueprint(article_bp, url_prefix='/api/articles')
    app.register_blueprint(volunteer_bp, url_prefix='/api/volunteers')

    @app.route('/api/ping')
    def ping():
        return jsonify({'msg':'pong'})

    return app
