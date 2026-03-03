# 🎓 API Escolar - Sistema de Gestión Académica

API REST desarrollada con Flask para la gestión de:

- 👩‍🎓 Estudiantes
- 📚 Materias
- 📝 Calificaciones
- 🔐 Autenticación con JWT
- 📊 Kardex y estadísticas académicas

Incluye pruebas automatizadas con pytest.

---

## 🚀 Tecnologías utilizadas

- Python 3.10+
- Flask
- Flask-SQLAlchemy
- Flask-JWT-Extended
- Pytest
- SQLite (modo desarrollo / testing)

---

## 📁 Estructura del proyecto

```
mi_api/
│
├── app/
│   ├── __init__.py        # create_app()
│   ├── models.py          # Modelos SQLAlchemy
│   ├── routes/            # Blueprints (auth, estudiantes, etc.)
│   └── extensions.py      # db, jwt
│
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_estudiantes.py
│   ├── test_calificaciones.py
│
├── run.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Instalación

1️⃣ Clonar el repositorio

```bash
git clone <repo_url>
cd mi_api
```

2️⃣ Crear entorno virtual

```bash
python -m venv .venv
```

3️⃣ Activarlo

Windows:
```bash
.venv\Scripts\activate
```

Mac/Linux:
```bash
source .venv/bin/activate
```

4️⃣ Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## ▶️ Ejecutar la aplicación

```bash
python run.py
```

La API estará disponible en:

```
http://127.0.0.1:5000
```

---

## 🔐 Autenticación

La API usa JWT.

### Registro

```
POST /api/auth/registro
```

Body:
```json
{
  "username": "docente1",
  "email": "docente@uni.mx",
  "password": "Segura123!",
  "rol": "docente"
}
```

---

### Login

```
POST /api/auth/login
```

Retorna:

```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "tipo": "Bearer",
  "usuario": { ... }
}
```

Para acceder a rutas protegidas:

```
Authorization: Bearer <token>
```

---

## 📚 Endpoints principales

### 👩‍🎓 Estudiantes

- `POST   /api/estudiantes/`
- `GET    /api/estudiantes/`
- `GET    /api/estudiantes/<id>`
- `PUT    /api/estudiantes/<id>`
- `DELETE /api/estudiantes/<id>`

---

### 📚 Materias

- `POST /api/materias/`

---

### 📝 Calificaciones

- `POST /api/calificaciones/`

---

### 📊 Kardex

- `GET /api/estudiantes/<id>/kardex`

Incluye:

- Promedio general
- Materias aprobadas
- Materias reprobadas
- Calificación máxima
- Calificación mínima
- Estatus académico

---

## 🧪 Ejecutar pruebas

```bash
pytest -v
```

Para mayor detalle:

```bash
pytest -v -s
```

---

## 📌 Reglas importantes implementadas

✔ Matrícula única  
✔ Username único  
✔ Validación de campos obligatorios  
✔ Calificaciones entre 0 y 100  
✔ Borrado lógico (activo = False)  
✔ Control de roles (admin / docente)  
✔ Rutas protegidas con JWT  

---

## 🛡 Control de roles

- `admin` puede acceder a rutas administrativas
- `docente` tiene acceso restringido
- Acceso indebido retorna `403 Forbidden`

---

## 📊 Lógica de Kardex

- Promedio ≥ 70 → "Regular"
- Promedio < 70 → "En riesgo"
- Sin calificaciones → mensaje informativo

---

## 👨‍💻 Autor

Proyecto académico para prácticas de:

- REST APIs
- Autenticación JWT
- Testing con Pytest
- Arquitectura modular en Flask

---

## 📄 Licencia

Uso académico.
