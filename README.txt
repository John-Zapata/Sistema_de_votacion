# Sistema de Votaciones API

API RESTful desarrollada en Python para gestionar un sistema de votaciones. Permite registrar votantes y candidatos, emitir votos garantizando que cada votante pueda votar una única vez y consultar estadísticas de la votación.

## Tecnologías Utilizadas

* Python 3
* FastAPI
* PostgreSQL
* SQLAlchemy
* Uvicorn

---

## Características

* Registro de votantes.
* Registro de candidatos.
* Emisión de votos.
* Restricción de un único voto por votante.
* Validación para evitar que un votante sea registrado como candidato y viceversa.
* Consulta de estadísticas de la votación.
* Documentación interactiva con Swagger.

---

## Requisitos Previos

Antes de ejecutar el proyecto, asegúrate de tener instalado:

* Python 3.x
* PostgreSQL
* Visual Studio Code (opcional)

---

## Instalación y Ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/john-zapata/sistema_votacion.git
cd sistema_votacion
```

### 2. Crear un entorno virtual

```bash
python -m venv venv
```

### 3. Activar el entorno virtual

**Windows**

```bash
venv\Scripts\activate
```

### 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 5. Crear la base de datos en PostgreSQL

Crear la base de datos:

```sql
CREATE DATABASE voting_system;
```

### 6. Configurar la conexión a la base de datos

En el archivo `database.py`, configurar la cadena de conexión con las credenciales de PostgreSQL:

```python
DATABASE_URL = "postgresql://postgres:123456@localhost/voting_system"
```

### 7. Ejecutar el proyecto

```bash
uvicorn main:app --reload
```

El servidor estará disponible en:

http://127.0.0.1:8000

Documentación Swagger:

http://127.0.0.1:8000/docs

---

# Endpoints Disponibles

## Votantes

### Registrar un votante

POST /voters

Ejemplo:

```json
{
  "name": "Juan Zapata",
  "email": "juan@gmail.com"
}
```

### Obtener todos los votantes

GET /voters

### Obtener un votante por ID

GET /voters/{id}

### Eliminar un votante

DELETE /voters/{id}

---

## Candidatos

### Registrar un candidato

POST /candidates

Ejemplo:

```json
{
  "name": "Pedro Pérez",
  "party": "Partido Azul"
}
```

### Obtener todos los candidatos

GET /candidates

### Obtener un candidato por ID

GET /candidates/{id}

### Eliminar un candidato

DELETE /candidates/{id}

---

## Votos

### Emitir un voto

POST /votes

Ejemplo:

```json
{
  "voter_id": 1,
  "candidate_id": 1
}
```

### Obtener todos los votos

GET /votes

### Obtener estadísticas de la votación

GET /votes/statistics

Respuesta de ejemplo:

```json
{
  "total_voters_voted": 1,
  "candidates": [
    {
      "id": 1,
      "name": "Pedro Pérez",
      "votes": 1,
      "percentage": 100.0
    }
  ]
}
```

---

## Validaciones Implementadas

* El correo electrónico de cada votante es único.
* Un votante solo puede emitir un voto.
* El candidato seleccionado debe existir.
* El votante debe existir.
* Al emitir un voto se actualiza automáticamente el campo `has_voted`.
* Al emitir un voto se incrementa automáticamente el contador de votos del candidato.
* Un votante no puede registrarse como candidato y un candidato no puede registrarse como votante.

---

## Capturas de Pantalla

Agregar las siguientes capturas antes de la entrega:

1. Documentación Swagger (`/docs`).
2. Registro de votantes y candidatos.
3. Emisión de un voto.
4. Respuesta del endpoint `/votes/statistics`.

