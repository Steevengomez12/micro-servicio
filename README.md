# 🚀 Microservicio de Gestión de Usuarios

Microservicio construido con **FastAPI** y **SQLite** que proporciona una API REST completa para gestión de usuarios. Incluye un API Gateway para enrutamiento y arquitectura de microservicios.

## 📋 Características

- ✅ **API RESTful** completa (CRUD)
- ✅ **SQLite** para persistencia de datos
- ✅ **API Gateway** para enrutamiento
- ✅ **Validación de datos** con Pydantic
- ✅ **Documentación automática** con Swagger/OpenAPI
- ✅ **Arquitectura de microservicios**
- ✅ **Docker & Docker Compose** para desarrollo local
- ✅ **Listo para desplegar en Render**

## 🛠️ Tecnologías

- **FastAPI** - Framework web moderno de Python
- **SQLite** - Base de datos SQL embebida
- **Pydantic** - Validación de datos
- **Uvicorn** - Servidor ASGI
- **httpx** - Cliente HTTP asíncrono
- **Docker** - Contenedorización

## 📁 Estructura del Proyecto

```
microservicio/
├── api_gateway/          # API Gateway (puerto 8000)
│   ├── __init__.py
│   ├── Dockerfile
│   └── main.py
├── user_service/         # Servicio de usuarios (puerto 8001)
│   ├── __init__.py
│   ├── Dockerfile
│   └── main.py
├── docker-compose.yml    # Configuración de Docker Compose
├── render.yaml          # Configuración para Render
├── requirements.txt      # Dependencias Python
├── start.bat            # Script de inicio (Windows)
├── stop.bat             # Script para detener (Windows)
├── test.bat             # Script de pruebas (Windows)
├── push_to_github.bat   # Script para subir a GitHub
├── DEPLOY_RENDER.md     # Guía de despliegue en Render
└── EXAMPLES.md          # Guía de uso con Postman
```

## 🚀 Inicio Rápido (Desarrollo Local)

### Prerequisitos

- Docker Desktop instalado
- Git instalado
- Postman (opcional, para pruebas)

### 1. Clonar el repositorio

```bash
git clone https://github.com/TU_USUARIO/microservicio-users-api.git
cd microservicio-users-api
```

### 2. Iniciar los servicios

**Windows:**
```bash
start.bat
```

**Linux/Mac:**
```bash
docker-compose up --build
```

### 3. Verificar que funciona

Abre tu navegador en:
- **Swagger UI Gateway**: http://localhost:8000/docs
- **Swagger UI User Service**: http://localhost:8001/docs

### 4. Probar con cURL

```bash
# Health check
curl http://localhost:8000/health

# Crear usuario
curl -X POST http://localhost:8000/api/users \
  -H "Content-Type: application/json" \
  -d '{"name": "Juan Pérez", "email": "juan@example.com"}'

# Obtener usuarios
curl http://localhost:8000/api/users
```

## 📡 Endpoints de la API

### API Gateway (Puerto 8000)

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/` | Información del gateway |
| GET | `/health` | Estado del servicio |
| GET | `/api/users` | Obtener todos los usuarios |
| POST | `/api/users` | Crear nuevo usuario |
| GET | `/api/users/{id}` | Obtener usuario por ID |
| PUT | `/api/users/{id}` | Actualizar usuario |
| DELETE | `/api/users/{id}` | Eliminar usuario |

### User Service (Puerto 8001)

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/` | Información del servicio |
| GET | `/health` | Estado del servicio |
| GET | `/users` | Obtener todos los usuarios |
| POST | `/users` | Crear nuevo usuario |
| GET | `/users/{id}` | Obtener usuario por ID |
| PUT | `/users/{id}` | Actualizar usuario |
| DELETE | `/users/{id}` | Eliminar usuario |

## 💾 Base de Datos

### SQLite

El proyecto usa **SQLite** para persistencia de datos:

- **Desarrollo local**: `users.db` en la raíz del proyecto
- **Render**: `/opt/render/project/src/users.db`

### Esquema de la tabla `users`

```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## 🧪 Pruebas con Postman

1. Importa la colección: `Microservicio_Postman_Collection.json`
2. Lee la guía completa en: `EXAMPLES.md`

### Secuencia de pruebas recomendada:

1. ✅ Health Check - Gateway
2. ✅ Health Check - User Service
3. ➕ Crear usuarios (POST)
4. 📋 Obtener todos los usuarios (GET)
5. 🔍 Obtener usuario por ID (GET)
6. ✏️ Actualizar usuario (PUT)
7. 🗑️ Eliminar usuario (DELETE)

## 🌐 Desplegar en Render

### Paso 1: Crear repositorio en GitHub

1. Ve a https://github.com/new
2. Crea un repositorio público o privado
3. Copia la URL del repositorio

### Paso 2: Subir código a GitHub

**Windows:**
```bash
push_to_github.bat
```

**Linux/Mac:**
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/TU_USUARIO/TU_REPO.git
git branch -M main
git push -u origin main
```

### Paso 3: Desplegar en Render

1. Ve a https://dashboard.render.com/
2. Click en **"New +"** → **"Blueprint"**
3. Conecta tu repositorio de GitHub
4. Render detectará el `render.yaml` automáticamente
5. Click en **"Apply"**
6. Espera 5-10 minutos

### Paso 4: Obtener URLs de producción

Después del despliegue exitoso:
- **API Gateway**: `https://microservicio-gateway.onrender.com`
- **User Service**: `https://microservicio-users.onrender.com`

📖 **Guía completa de despliegue**: Lee `DEPLOY_RENDER.md`

## 🔐 Variables de Entorno

### User Service

| Variable | Valor | Descripción |
|----------|-------|-------------|
| `PYTHON_VERSION` | `3.11.0` | Versión de Python |
| `DATABASE_PATH` | `/opt/render/project/src/users.db` | Ruta de SQLite |

### API Gateway

| Variable | Valor | Descripción |
|----------|-------|-------------|
| `PYTHON_VERSION` | `3.11.0` | Versión de Python |
| `USER_SERVICE_URL` | `microservicio-users.onrender.com` | URL del User Service |
| `USER_SERVICE_PORT` | `443` | Puerto HTTPS |

## 🛑 Detener los servicios

**Windows:**
```bash
stop.bat
```

**Linux/Mac:**
```bash
docker-compose down
```

## 📊 Logs y Monitoreo

### Ver logs en tiempo real

```bash
# Todos los servicios
docker-compose logs -f

# Solo API Gateway
docker-compose logs -f api_gateway

# Solo User Service
docker-compose logs -f user_service
```

### Ver contenedores corriendo

```bash
docker ps
```

## 🐛 Troubleshooting

### Los servicios no inician

```bash
# Reconstruir todo desde cero
docker-compose down -v
docker-compose up --build
```

### Error de conexión entre servicios

Verifica que ambos servicios estén corriendo:
```bash
docker ps
```

### Base de datos se pierde

En desarrollo local con Docker, la base de datos persiste en el volumen.
En Render (plan free), la base de datos se pierde en cada redespliegue.

**Solución**: Migrar a PostgreSQL para producción.

## 📚 Documentación Adicional

- 📖 [EXAMPLES.md](EXAMPLES.md) - Guía completa de uso con Postman
- 📖 [DEPLOY_RENDER.md](DEPLOY_RENDER.md) - Guía paso a paso para desplegar en Render
- 📖 [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Resumen del proyecto
- 📖 [QUICK_START.md](QUICK_START.md) - Inicio rápido

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## 👨‍💻 Autor

**Tu Nombre**
- GitHub: [@TU_USUARIO](https://github.com/TU_USUARIO)

## 🙏 Agradecimientos

- FastAPI por el excelente framework
- Render por el hosting gratuito
- La comunidad de Python

---

**¿Necesitas ayuda?** Abre un issue en GitHub o revisa la documentación en los archivos MD del proyecto.

**¡Disfruta construyendo con microservicios!** 🎉

# micro-servicio
