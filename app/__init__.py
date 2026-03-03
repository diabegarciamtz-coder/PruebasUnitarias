from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from app.routes.materias import materias_bp
from app.routes.calificaciones import calificaciones_bp
from app.routes.productos import productos_bp
from app.routes.ordenes import ordenes_bp
from app.routes.reportes import reportes_bp

db = SQLAlchemy()
jwt = JWTManager()

def create_app(config_class="app.config.TestingConfig"):
    app = Flask(__name__)
    app.config.from_object(config_class)
    app.register_blueprint(materias_bp)
    app.register_blueprint(calificaciones_bp)
    app.register_blueprint(productos_bp)
    app.register_blueprint(ordenes_bp)
    app.register_blueprint(reportes_bp)

    db.init_app(app)
    jwt.init_app(app)

    from app.routes.estudiantes import estudiantes_bp
    from app.routes.auth import auth_bp
    from app.routes.admin import admin_bp

    app.register_blueprint(estudiantes_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)

    with app.app_context():
        db.create_all()

    return app