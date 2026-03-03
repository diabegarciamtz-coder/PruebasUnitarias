from app import db

class Calificacion(db.Model):
    __tablename__ = "calificaciones"

    id = db.Column(db.Integer, primary_key=True)
    estudiante_id = db.Column(db.Integer, db.ForeignKey("estudiantes.id"), nullable=False)
    materia_id = db.Column(db.Integer, db.ForeignKey("materias.id"), nullable=False)
    calificacion = db.Column(db.Float, nullable=False)
    periodo = db.Column(db.String(20))

    estudiante = db.relationship("Estudiante", backref="calificaciones")
    materia = db.relationship("Materia")

    def to_dict(self):
        return {
            "id": self.id,
            "estudiante_id": self.estudiante_id,
            "materia_id": self.materia_id,
            "calificacion": self.calificacion,
            "periodo": self.periodo,
            "aprobado": self.calificacion >= 70
        }