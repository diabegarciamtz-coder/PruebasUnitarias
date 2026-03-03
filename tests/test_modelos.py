import pytest
from app.models.estudiante import Estudiante
from app.models.usuario import Usuario
from app.models.materia import Materia


class TestModeloEstudiante:

    def test_crear_estudiante_con_datos_validos(self, session):
        datos = {
            "matricula": "ITIC001",
            "nombre": "Maria",
            "apellido": "Gonzalez",
            "email": "maria@uni.edu.mx",
            "carrera": "ITIC",
            "semestre": 5
        }

        est = Estudiante(**datos)
        session.add(est)
        session.commit()

        assert est.id is not None
        assert est.nombre == "Maria"
        assert est.activo == True
        assert est.semestre == 5
        assert est.fecha_registro is not None


class TestModeloUsuario:

    def test_password_se_hashea_al_guardar(self, session):
        usuario = Usuario(username="profe01", email="profe@uni.mx")
        usuario.set_password("MiPassword123")

        assert usuario.password_hash != "MiPassword123"
        assert len(usuario.password_hash) > 50


class TestModeloMateria:

    def test_crear_materia_exitosamente(self, session):
        materia = Materia(
            clave="PROG101",
            nombre="Programacion Web",
            creditos=5,
            docente="Dr Hernandez"
        )

        session.add(materia)
        session.commit()

        assert materia.id is not None
        assert materia.clave == "PROG101"
        assert materia.creditos == 5