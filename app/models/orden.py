from app import db
from datetime import datetime

class Orden(db.Model):
    __tablename__ = "ordenes"

    id = db.Column(db.Integer, primary_key=True)
    cliente_id = db.Column(db.Integer, nullable=False)
    total = db.Column(db.Float, default=0)
    fecha = db.Column(db.DateTime, default=datetime.utcnow)

    productos = db.relationship("OrdenProducto", backref="orden", cascade="all, delete")