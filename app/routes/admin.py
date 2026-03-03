from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.usuario import Usuario
from app import db

admin_bp = Blueprint("admin", __name__, url_prefix="/api/admin")


@admin_bp.route("/usuarios/<int:id>", methods=["DELETE"])
@jwt_required()
def eliminar_usuario(id):
    identidad = get_jwt_identity()

    if identidad["rol"] != "admin":
        return jsonify({"error": "Acceso prohibido"}), 403

    usuario = Usuario.query.get(id)
    if not usuario:
        return jsonify({"error": "No encontrado"}), 404

    db.session.delete(usuario)
    db.session.commit()

    return jsonify({"mensaje": "Usuario eliminado"}), 200