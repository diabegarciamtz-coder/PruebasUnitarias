from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.usuario import Usuario
from app.models.orden import Orden
from app.models.orden_producto import OrdenProducto
from app import db
from sqlalchemy import func

reportes_bp = Blueprint("reportes", __name__, url_prefix="/api/reportes")


@reportes_bp.route("/ventas", methods=["GET"])
@jwt_required()
def reporte_ventas():
    user_id = get_jwt_identity()
    user = Usuario.query.get(user_id)

    if user.rol != "admin":
        return jsonify({"error": "Forbidden"}), 403

    total_ordenes = Orden.query.count()
    ingresos = db.session.query(func.sum(Orden.total)).scalar() or 0

    top = db.session.query(
        OrdenProducto.producto_id,
        func.sum(OrdenProducto.cantidad).label("cantidad")
    ).group_by(OrdenProducto.producto_id)\
     .order_by(func.sum(OrdenProducto.cantidad).desc())\
     .all()

    return jsonify({
        "resumen": {
            "total_ordenes": total_ordenes,
            "ingresos": ingresos
        },
        "top_productos": [
            {"producto_id": t[0], "cantidad_vendida": int(t[1])}
            for t in top
        ]
    }), 200