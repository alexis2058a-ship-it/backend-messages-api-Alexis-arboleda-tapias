#Backend Messages API 

API RESTful desarrollada en Python con FastAPI para el procesamiento y almacenamiento de mensajes de chat.

#Descripción General

Este proyecto implementa una API backend que permite:
Recibir mensajes de chat
Validar el formato del mensaje
Filtrar contenido inapropiado
Agregar metadata (conteo de palabras y caracteres)
Almacenar mensajes en una base de datos SQLite
Consultar mensajes por sesión con paginación y filtro por remitente
La aplicación sigue principios de arquitectura limpia, separando responsabilidades en:
Routers (endpoints)
Services (lógica de negocio)
Repository (acceso a base de datos)

#Stack Tecnológico

Python 3.14
FastAPI
SQLAlchemy
SQLite
Pytest
Uvicorn

#Estructura del Proyecto

backend-messages-api/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── repository.py
│   ├── services.py
│   └── routers/
│       └── messages.py
│
├── tests/
│   └── test_messages.py
│
├── requirements.txt
├── .gitignore
└── README.md


#Instalación y Ejecución

1 Clonar el repositorio
git clone <URL_DEL_REPOSITORIO>
cd backend-messages-api
2 Crear entorno virtual
python -m venv venv
venv\Scripts\activate
3 Instalar dependencias
pip install -r requirements.txt
Ejecutar el servidor
uvicorn app.main:app --reload

#La API estará disponible en:
http://127.0.0.1:8000
Documentación automática:
http://127.0.0.1:8000/docs

#Endpoint: Crear Mensaje
POST /api/messages/
Ejemplo de request:
{
  "message_id": "msg-123",
  "session_id": "session-abc",
  "content": "Hola mundo",
  "timestamp": "2026-02-26T20:00:00",
  "sender": "user"
}

Procesamiento realizado:

Validación automática del esquema
Filtrado de palabras prohibidas

Cálculo de:
word_count
character_count
Agregado de processed_at en UTC

#Endpoint: Obtener Mensajes
GET /api/messages/{session_id}

Parámetros opcionales:

limit (por defecto 10)
offset (por defecto 0)
sender (user o system)

#Manejo de Errores

La API implementa:

Validación automática con FastAPI/Pydantic (422)
Control de duplicados en message_id (400)
Manejo de errores internos (500)
Respuestas estructuradas con código y mensaje

Ejemplo de error por duplicado:
{
  "status": "error",
  "error": {
    "code": "DUPLICATE_MESSAGE_ID",
    "message": "El message_id ya existe",
    "details": "Debe ser único"
  }
}

#Pruebas

Para ejecutar las pruebas:
pytest

Las pruebas cubren:

Creación exitosa de mensaje
Manejo de duplicados
Consulta de mensajes por sesión

Las pruebas cubren:
Creación exitosa de mensaje
Manejo de duplicados
Consulta de mensajes por sesión

Autor

Alexis Arboleda
Prueba Técnica Backend Python