from flask import Blueprint, request, jsonify
from app import db
from app.models.calificacion import Calificacion
from app.models.estudiante import Estudiante
from app.models.materia import Materia

calificaciones_bp = Blueprint(
    "calificaciones",
    __name__,
    url_prefix="/api/calificaciones"
)


@calificaciones_bp.route("/", methods=["POST"])
def registrar_calificacion():
    data = request.get_json()

    cal = data.get("calificacion")

    if cal is None or cal < 0 or cal > 100:
        return jsonify({"error": "Calificación fuera de rango"}), 400

    if not Estudiante.query.get(data["estudiante_id"]):
        return jsonify({"error": "Estudiante no existe"}), 404

    if not Materia.query.get(data["materia_id"]):
        return jsonify({"error": "Materia no existe"}), 404

    nueva = Calificacion(**data)
    db.session.add(nueva)
    db.session.commit()

    return jsonify(nueva.to_dict()), 201