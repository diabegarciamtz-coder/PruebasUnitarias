from flask import Blueprint, request, jsonify
from app import db
from app.models.estudiante import Estudiante

estudiantes_bp = Blueprint(
    "estudiantes",
    __name__,
    url_prefix="/api/estudiantes"
)

# -------------------------------
# CREAR
# -------------------------------
@estudiantes_bp.route("/", methods=["POST"])
def crear_estudiante():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Body vacío"}), 400

    campos_requeridos = ["matricula", "nombre", "apellido", "email", "carrera"]

    for campo in campos_requeridos:
        if campo not in data:
            return jsonify({"error": f"El campo {campo} es requerido"}), 400

    if Estudiante.query.filter_by(matricula=data["matricula"]).first():
        return jsonify({"error": "Matrícula duplicada"}), 409

    estudiante = Estudiante(**data)
    db.session.add(estudiante)
    db.session.commit()

    return jsonify({"estudiante": estudiante.to_dict()}), 201


# -------------------------------
# LISTAR
# -------------------------------
@estudiantes_bp.route("/", methods=["GET"])
def listar_estudiantes():
    pagina = request.args.get("pagina", 1, type=int)
    por_pagina = request.args.get("por_pagina", 10, type=int)

    query = Estudiante.query.filter_by(activo=True)
    paginacion = query.paginate(page=pagina, per_page=por_pagina, error_out=False)

    return jsonify({
        "estudiantes": [e.to_dict() for e in paginacion.items],
        "total": paginacion.total,
        "paginas": paginacion.pages
    }), 200


# -------------------------------
# OBTENER POR ID
# -------------------------------
@estudiantes_bp.route("/<int:id>", methods=["GET"])
def obtener_estudiante(id):
    estudiante = Estudiante.query.get(id)

    if not estudiante:
        return jsonify({"error": "No encontrado"}), 404

    return jsonify(estudiante.to_dict()), 200


# -------------------------------
# ACTUALIZAR
# -------------------------------
@estudiantes_bp.route("/<int:id>", methods=["PUT"])
def actualizar_estudiante(id):
    estudiante = Estudiante.query.get(id)

    if not estudiante:
        return jsonify({"error": "No encontrado"}), 404

    data = request.get_json()

    for key, value in data.items():
        if hasattr(estudiante, key):
            setattr(estudiante, key, value)

    db.session.commit()

    return jsonify({"estudiante": estudiante.to_dict()}), 200


# -------------------------------
# BORRADO LÓGICO
# -------------------------------
@estudiantes_bp.route("/<int:id>", methods=["DELETE"])
def eliminar_estudiante(id):
    estudiante = Estudiante.query.get(id)

    if not estudiante:
        return jsonify({"error": "No encontrado"}), 404

    estudiante.activo = False
    db.session.commit()

    return jsonify({"mensaje": "Estudiante desactivado"}), 200

