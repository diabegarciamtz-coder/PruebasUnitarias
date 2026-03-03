class TestingConfig:
    TESTING = True
    SECRET_KEY = "super-secret"
    JWT_SECRET_KEY = "jwt-secret"
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    SQLALCHEMY_TRACK_MODIFICATIONS = False