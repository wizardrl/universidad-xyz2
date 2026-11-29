# Universidad XYZ – Plataforma de Gestión Académica

Plataforma de gestión académica desarrollada mediante una arquitectura de **microservicios**, utilizando Python, FastAPI y PostgreSQL. El proyecto permite gestionar información de estudiantes y cursos de manera independiente a través de API REST.

## 1. Descripción del proyecto

El sistema está compuesto por dos microservicios independientes:

- **Students Service:** administra la información de los estudiantes.
- **Courses Service:** administra la información de los cursos académicos.

Cada microservicio cuenta con su propia API REST y base de datos PostgreSQL. La infraestructura se ejecuta mediante Docker y Docker Compose, facilitando el despliegue y la administración del sistema.

## 2. Objetivos

- Implementar una arquitectura basada en microservicios.
- Desarrollar servicios REST utilizando FastAPI.
- Gestionar bases de datos relacionales independientes con PostgreSQL.
- Implementar operaciones CRUD.
- Aplicar validaciones de datos y manejo de errores HTTP.
- Automatizar pruebas mediante Pytest.
- Contenerizar los servicios utilizando Docker.

## 3. Arquitectura del sistema

La solución utiliza una arquitectura de microservicios con dos servicios independientes y un servidor PostgreSQL.

```text
                  CLIENTE
                     |
          +----------+----------+
          |                     |
          v                     v
  Students Service       Courses Service
     FastAPI                 FastAPI
    Puerto 8001             Puerto 8002
          |                     |
          v                     v
     students_db           courses_db
          |                     |
          +----------+----------+
                     |
                 PostgreSQL
                  Puerto 5432
```

**Nota:** Ambos microservicios se ejecutan de manera independiente y utilizan bases de datos separadas dentro del mismo servidor PostgreSQL.

## 4. Tecnologías utilizadas

| Tecnología | Descripción |
|---|---|
| Python | Lenguaje de programación |
| FastAPI | Desarrollo de API REST |
| PostgreSQL | Sistema de gestión de bases de datos |
| SQLAlchemy | ORM para interacción con la base de datos |
| Pydantic | Validación y gestión de datos |
| Pytest | Pruebas automatizadas |
| HTTPX | Cliente HTTP para pruebas |
| Docker | Contenerización de aplicaciones |
| Docker Compose | Orquestación de contenedores |
| Git y GitHub | Control de versiones |

## 5. Estructura del proyecto

```text
universidad-xyz/
│
├── students-service/
│   ├── app/
│   │   ├── api/
│   │   ├── database/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   ├── tests/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── README.md
│
├── courses-service/
│   ├── app/
│   │   ├── api/
│   │   ├── database/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   ├── tests/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── README.md
│
├── database/
│   └── init/
│
├── docs/
│
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

## 6. Requisitos previos

Para ejecutar el proyecto se necesita:

- Python 3.13 o superior (para ejecución local).
- Docker.
- Docker Compose.
- Git.

## 7. Instalación y ejecución

### Paso 1. Clonar el repositorio

```bash
git clone https://github.com/wizardrl/universidad-xyz2.git
cd universidad-xyz
```

### Paso 2. Configurar las variables de entorno

Crear el archivo `.env` a partir del archivo de ejemplo:

```bash
cp .env.example .env
```

Editar el archivo `.env` y configurar las credenciales de PostgreSQL:

```env
POSTGRES_USER=xyz_user
POSTGRES_PASSWORD=your_password_here
POSTGRES_PORT=5432
```

**Importante:** No publicar el archivo `.env`, ya que contiene credenciales privadas.

### Paso 3. Levantar los contenedores

Desde la raíz del proyecto ejecutar:

```bash
docker compose up -d --build
```

Este comando construye las imágenes y ejecuta los siguientes servicios:

- PostgreSQL.
- Students Service.
- Courses Service.

### Paso 4. Verificar los contenedores

```bash
docker compose ps
```

Para consultar los registros de ejecución:

```bash
docker compose logs -f
```

### Paso 5. Detener los servicios

```bash
docker compose down
```

Este comando detiene los contenedores sin eliminar los datos persistentes de PostgreSQL.

## 8. Documentación de las API

FastAPI proporciona documentación interactiva mediante Swagger UI.

| Microservicio | Documentación | Puerto |
|---|---|---|
| Students Service | http://localhost:8001/docs | 8001 |
| Courses Service | http://localhost:8002/docs | 8002 |

También se puede consultar la documentación OpenAPI:

- Students: `http://localhost:8001/openapi.json`
- Courses: `http://localhost:8002/openapi.json`

## 9. Endpoints disponibles

### Students Service

Base URL: `http://localhost:8001/api/v1/students`

| Método | Endpoint | Descripción |
|---|---|---|
| POST | `/` | Registrar estudiante |
| GET | `/` | Listar estudiantes |
| GET | `/{id}` | Consultar estudiante por ID |
| PUT | `/{id}` | Actualizar estudiante |
| DELETE | `/{id}` | Eliminar estudiante |

### Courses Service

Base URL: `http://localhost:8002/api/v1/courses`

| Método | Endpoint | Descripción |
|---|---|---|
| POST | `/` | Registrar curso |
| GET | `/` | Listar cursos |
| GET | `/{id}` | Consultar curso por ID |
| PUT | `/{id}` | Actualizar curso |
| DELETE | `/{id}` | Eliminar curso |

### Health Checks

Ambos microservicios proporcionan endpoints para verificar su estado:

- `/health`: comprueba el estado del servicio.
- `/health/db`: comprueba la conexión con la base de datos.

## 10. Pruebas automatizadas

El proyecto utiliza Pytest y HTTPX para verificar el funcionamiento de los endpoints.

Resultados obtenidos durante el desarrollo:

| Microservicio | Pruebas aprobadas |
|---|---:|
| Students Service | 7 |
| Courses Service | 8 |
| **Total** | **15** |

Para ejecutar las pruebas de Students Service:

```bash
cd students-service
python -m pytest -v
```

Para ejecutar las pruebas de Courses Service:

```bash
cd courses-service
python -m pytest -v
```

**Nota:** Las pruebas utilizan bases de datos independientes de las bases de datos de desarrollo.

## 11. Códigos de respuesta HTTP

| Código | Descripción |
|---|---|
| 200 | Solicitud procesada correctamente |
| 201 | Recurso creado correctamente |
| 204 | Recurso eliminado correctamente |
| 400 | Solicitud incorrecta |
| 404 | Recurso no encontrado |
| 409 | Conflicto por registro duplicado |
| 422 | Error de validación de datos |
| 500 | Error interno del servidor |

## 12. Consideraciones de seguridad

- Las credenciales se gestionan mediante variables de entorno.
- El archivo `.env` está excluido del control de versiones.
- El archivo `.env.example` proporciona una plantilla de configuración.
- Cada microservicio utiliza una base de datos independiente.

## 13. Estado del proyecto

**Implementado:**
- Arquitectura de microservicios.
- Students Service con operaciones CRUD.
- Courses Service con operaciones CRUD.
- Persistencia mediante PostgreSQL.
- Validaciones y manejo de errores.
- Pruebas automatizadas.
- Contenerización con Docker.
- Orquestación mediante Docker Compose.

## 14. Autor

**David Romero**

Proyecto académico – Plataforma de Gestión Académica Universidad XYZ.

Desarrollado como parte de las actividades académicas de Ingeniería de Sistemas e Informática.
