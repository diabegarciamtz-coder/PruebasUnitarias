from flask import Blueprint, request, jsonify
from flask_jwt_extended import (
    create_access_token,
    jwt_required,
    get_jwt_identity
)
from app import db
from app.models.usuario import Usuario

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


# ======================
# REGISTRO
# ======================
@auth_bp.route("/registro", methods=["POST"])
def registro():
    data = request.get_json()

    required = ["username", "email", "password"]
    for campo in required:
        if campo not in data:
            return jsonify({"error": f"{campo} requerido"}), 400

    if Usuario.query.filter_by(username=data["username"]).first():
        return jsonify({"error": "Username duplicado"}), 409

    usuario = Usuario(
        username=data["username"],
        email=data["email"],
        rol=data.get("rol", "docente")
    )
    usuario.set_password(data["password"])

    db.session.add(usuario)
    db.session.commit()

    return jsonify({
        "id": usuario.id,
        "mensaje": "Usuario registrado correctamente"
    }), 201


# ======================
# LOGIN
# ======================
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    usuario = Usuario.query.filter_by(username=data.get("username")).first()

    if not usuario or not usuario.check_password(data.get("password")):
        return jsonify({"error": "Credenciales inválidas"}), 401

    token = create_access_token(identity={
        "id": usuario.id,
        "username": usuario.username,
        "rol": usuario.rol
    })

    return jsonify({
        "token": token,
        "tipo": "Bearer",
        "usuario": usuario.to_dict()
    }), 200


# ======================
# PERFIL (PROTEGIDA)
# ======================
@auth_bp.route("/perfil", methods=["GET"])
@jwt_required()
def perfil():
    identidad = get_jwt_identity()
    return jsonify({"usuario": identidad}), 200