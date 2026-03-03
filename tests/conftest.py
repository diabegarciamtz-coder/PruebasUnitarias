import pytest
from app import create_app, db as _db
from app.models.estudiante import Estudiante
from app.models.usuario import Usuario
from app.config import TestingConfig


# ─── Fixture: Aplicación de prueba ───────────────────────────────────
@pytest.fixture(scope="session")
def app():
    """
    Crea la aplicación Flask en modo de pruebas.
    Se ejecuta una sola vez por sesión.
    """
    app = create_app(TestingConfig)
    yield app


# ─── Fixture: Base de datos ──────────────────────────────────────────
@pytest.fixture(scope="session")
def db(app):
    """
    Crea las tablas en la BD de prueba (SQLite en memoria).
    Nunca toca la BD real.
    """
    with app.app_context():
        _db.create_all()
        yield _db
        _db.drop_all()


# ─── Fixture: Transacción limpia por prueba ──────────────────────────
@pytest.fixture(scope="function")
def session(db):
    """
    Cada prueba corre dentro de una transacción
    que se revierte al finalizar.
    """
    connection = db.engine.connect()
    transaction = connection.begin()

    db.session.bind = connection

    yield db.session

    db.session.remove()
    transaction.rollback()
    connection.close()


# ─── Fixture: Cliente HTTP de prueba ─────────────────────────────────
@pytest.fixture(scope="function")
def client(app):
    """Cliente HTTP para simular peticiones sin levantar servidor."""
    return app.test_client()


# ─── Fixture: Datos de estudiante ────────────────────────────────────
@pytest.fixture
def estudiante_data():
    """Datos válidos de un estudiante."""
    return {
        "matricula": "TEST001",
        "nombre": "Carlos",
        "apellido": "Ramírez",
        "email": "carlos@test.edu.mx",
        "carrera": "ITIC",
        "semestre": 5
    }


# ─── Fixture: Token JWT de prueba ────────────────────────────────────
@pytest.fixture
def auth_headers(client):
    """
    Genera un token JWT válido para pruebas de rutas protegidas.
    """
    client.post("/api/auth/registro", json={
        "username": "docente_test",
        "email": "doc@test.mx",
        "password": "Password123!",
        "rol": "docente"
    })

    resp = client.post("/api/auth/login", json={
        "username": "docente_test",
        "password": "Password123!"
    })

    token = resp.get_json()["token"]

    return {
        "Authorization": f"Bearer {token}"
    }
    
    
@pytest.fixture(scope="session")
def app():
    app = create_app()
    return app

@pytest.fixture(scope="function")
def client(app):
    return app.test_client()

@pytest.fixture(scope="function")
def db(app):
    with app.app_context():
        _db.create_all()
        yield _db
        _db.session.remove()
        _db.drop_all()

@pytest.fixture
def auth_headers(client):
    # Crear usuario docente
    client.post("/api/auth/registro", json={
        "username": "docente_test",
        "email": "docente@test.mx",
        "password": "TestPass1!",
        "rol": "docente"
    }) 
    
    # Login
    resp = client.post("/api/auth/login", json={
        "username": "docente_test",
        "password": "TestPass1!"
    })

    token = resp.get_json()["token"]

    return {
        "Authorization": f"Bearer {token}"
    }