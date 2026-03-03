from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app import db
from app.models.producto import Producto
from app.models.orden import Orden
from app.models.orden_producto import OrdenProducto

ordenes_bp = Blueprint("ordenes", __name__, url_prefix="/api/ordenes")


@ordenes_bp.route("/", methods=["POST"])
@jwt_required()
def crear_orden():
    data = request.get_json()

    productos = data["productos"]

    total = 0
    items = []

    # 🔒 Verificación de stock primero
    for item in productos:
        producto = Producto.query.get(item["producto_id"])
        if not producto or producto.stock < item["cantidad"]:
            return jsonify({"error": "Stock insuficiente"}), 400

    # 🧠 Si todo está bien, ahora sí descontamos
    orden = Orden(cliente_id=data["cliente_id"])
    db.session.add(orden)

    for item in productos:
        producto = Producto.query.get(item["producto_id"])

        producto.stock -= item["cantidad"]

        subtotal = producto.precio * item["cantidad"]
        total += subtotal

        op = OrdenProducto(
            orden=orden,
            producto_id=producto.id,
            cantidad=item["cantidad"],
            precio_unitario=producto.precio
        )

        db.session.add(op)

    orden.total = total
    db.session.commit()

    return jsonify({
        "orden_id": orden.id,
        "productos_comprados": len(productos),
        "total": total
    }), 201