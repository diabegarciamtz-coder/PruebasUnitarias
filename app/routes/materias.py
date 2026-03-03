from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app import db
from app.models.materia import Materia

materias_bp = Blueprint("materias", __name__, url_prefix="/api/materias")


@materias_bp.route("/", methods=["POST"])
@jwt_required()
def crear_materia():
    data = request.get_json()

    if Materia.query.filter_by(clave=data["clave"]).first():
        return jsonify({"error": "Clave duplicada"}), 409

    materia = Materia(**data)
    db.session.add(materia)
    db.session.commit()

    return jsonify({"materia": materia.to_dict()}), 201