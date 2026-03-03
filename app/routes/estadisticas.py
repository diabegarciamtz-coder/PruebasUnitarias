from app.models.calificacion import Calificacion
from statistics import mean


@estudiantes_bp.route("/<int:id>/kardex", methods=["GET"])
def kardex(id):
    estudiante = Estudiante.query.get(id)

    if not estudiante:
        return jsonify({"error": "No encontrado"}), 404

    calificaciones = Calificacion.query.filter_by(estudiante_id=id).all()

    if not calificaciones:
        return jsonify({
            "calificaciones": [],
            "mensaje": "Sin calificaciones registradas"
        }), 200

    valores = [c.calificacion for c in calificaciones]

    promedio = round(mean(valores), 1)
    aprobadas = len([v for v in valores if v >= 70])
    reprobadas = len([v for v in valores if v < 70])

    estadisticas = {
        "promedio_general": promedio,
        "total_materias": len(valores),
        "materias_aprobadas": aprobadas,
        "materias_reprobadas": reprobadas,
        "calificacion_maxima": max(valores),
        "calificacion_minima": min(valores),
        "estatus": "Regular" if promedio >= 70 else "En riesgo"
    }

    return jsonify({
        "calificaciones": [c.to_dict() for c in calificaciones],
        "estadisticas": estadisticas
    }), 200