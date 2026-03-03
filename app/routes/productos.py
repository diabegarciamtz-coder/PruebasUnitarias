from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models.producto import Producto
from app.models.usuario import Usuario

productos_bp = Blueprint("productos", __name__, url_prefix="/api/productos")


@productos_bp.route("/", methods=["POST"])
@jwt_required()
def crear_producto():
    user_id = get_jwt_identity()
    user = Usuario.query.get(user_id)

    if user.rol != "admin":
        return jsonify({"error": "No autorizado"}), 403

    data = request.get_json()

    if Producto.query.filter_by(sku=data["sku"]).first():
        return jsonify({"error": "SKU duplicado"}), 409

    producto = Producto(**data)
    db.session.add(producto)
    db.session.commit()

    return jsonify({"producto": producto.to_dict()}), 201


@productos_bp.route("/", methods=["GET"])
def listar_productos():
    buscar = request.args.get("buscar")

    query = Producto.query

    if buscar:
        query = query.filter(Producto.nombre.ilike(f"%{buscar}%"))

    productos = query.all()

    return jsonify({
        "productos": [p.to_dict() for p in productos]
    }), 200


@productos_bp.route("/<int:id>", methods=["GET"])
def obtener_producto(id):
    producto = Producto.query.get_or_404(id)
    return jsonify(producto.to_dict()), 200