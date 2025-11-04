# 🚀 Despliegue en Render - Guía Completa

## 📋 Pre-requisitos

1. ✅ Cuenta en [Render.com](https://render.com) (gratis)
2. ✅ Cuenta en [GitHub.com](https://github.com)
3. ✅ Git instalado en tu computadora

---

## 📤 PASO 1: Subir el proyecto a GitHub

### 1.1 Crear repositorio en GitHub

1. Ve a https://github.com/new
2. Nombre del repositorio: `microservicio-users-api`
3. Descripción: `Microservicio de gestión de usuarios con FastAPI y SQLite`
4. Selecciona: **Public** (o Private si prefieres)
5. **NO** marques ninguna opción (README, .gitignore, license)
6. Click en **"Create repository"**

### 1.2 Subir código a GitHub

Abre una terminal en la carpeta del proyecto y ejecuta:

```bash
# Inicializar git (si no está inicializado)
git init

# Agregar todos los archivos
git add .

# Hacer commit
git commit -m "Initial commit: Microservicio con SQLite para Render"

# Conectar con GitHub (reemplaza TU_USUARIO y TU_REPO)
git remote add origin https://github.com/TU_USUARIO/microservicio-users-api.git

# Renombrar rama a main (si es necesario)
git branch -M main

# Subir código
git push -u origin main
```

**💡 Tip:** Reemplaza `TU_USUARIO` con tu nombre de usuario de GitHub

---

## 🌐 PASO 2: Desplegar en Render

### Opción A: Usando Blueprint (RECOMENDADO - Automático)

#### 2.1 Ir a Render Dashboard

1. Ve a https://dashboard.render.com/
2. Inicia sesión o crea una cuenta

#### 2.2 Crear Blueprint

1. Click en **"New +"** (esquina superior derecha)
2. Selecciona **"Blueprint"**
3. Click en **"Connect a repository"**
4. Autoriza a Render para acceder a GitHub
5. Busca y selecciona tu repositorio: `microservicio-users-api`
6. Click en **"Connect"**

#### 2.3 Configurar Blueprint

Render detectará automáticamente el archivo `render.yaml` y mostrará:

- ✅ **microservicio-users** (User Service)
- ✅ **microservicio-gateway** (API Gateway)

**Configuración que aparecerá automáticamente:**

| Servicio | Configuración |
|----------|---------------|
| **microservicio-users** | Python 3.11, SQLite en `/opt/render/project/src/users.db` |
| **microservicio-gateway** | Python 3.11, conectado automáticamente a users |

7. Click en **"Apply"**
8. Espera 5-10 minutos mientras Render construye y despliega los servicios

---

### Opción B: Despliegue Manual (Paso a Paso)

#### 2.1 Desplegar User Service

1. En Render Dashboard, click en **"New +"** → **"Web Service"**
2. Click en **"Build and deploy from a Git repository"**
3. Selecciona tu repositorio de GitHub
4. Configurar:

| Campo | Valor |
|-------|-------|
| **Name** | `microservicio-users` |
| **Region** | `Oregon (US West)` |
| **Branch** | `main` |
| **Root Directory** | *(dejar vacío)* |
| **Environment** | `Python 3` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `uvicorn user_service.main:app --host 0.0.0.0 --port $PORT` |
| **Instance Type** | `Free` |

5. En **"Advanced"** → **"Environment Variables"**, agregar:

| Key | Value |
|-----|-------|
| `PYTHON_VERSION` | `3.11.0` |
| `DATABASE_PATH` | `/opt/render/project/src/users.db` |

6. Click en **"Create Web Service"**
7. Espera 5-10 minutos mientras se construye
8. **Guarda la URL** que Render te da (ejemplo: `https://microservicio-users.onrender.com`)

#### 2.2 Desplegar API Gateway

1. En Render Dashboard, click en **"New +"** → **"Web Service"**
2. Selecciona el mismo repositorio
3. Configurar:

| Campo | Valor |
|-------|-------|
| **Name** | `microservicio-gateway` |
| **Region** | `Oregon (US West)` |
| **Branch** | `main` |
| **Root Directory** | *(dejar vacío)* |
| **Environment** | `Python 3` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `uvicorn api_gateway.main:app --host 0.0.0.0 --port $PORT` |
| **Instance Type** | `Free` |

4. En **"Advanced"** → **"Environment Variables"**, agregar:

| Key | Value |
|-----|-------|
| `PYTHON_VERSION` | `3.11.0` |
| `USER_SERVICE_URL` | `microservicio-users.onrender.com` *(sin https://)* |
| `USER_SERVICE_PORT` | `443` |

5. Click en **"Create Web Service"**
6. Espera 5-10 minutos mientras se construye

---

## 🔐 PASO 3: Variables de Entorno

### Variables del User Service

| Variable | Valor | Descripción |
|----------|-------|-------------|
| `PYTHON_VERSION` | `3.11.0` | Versión de Python a usar |
| `DATABASE_PATH` | `/opt/render/project/src/users.db` | Ruta del archivo SQLite |

### Variables del API Gateway

| Variable | Valor | Descripción |
|----------|-------|-------------|
| `PYTHON_VERSION` | `3.11.0` | Versión de Python a usar |
| `USER_SERVICE_URL` | `microservicio-users.onrender.com` | URL del User Service (sin https://) |
| `USER_SERVICE_PORT` | `443` | Puerto HTTPS de Render |

**💡 Cómo editar variables:**
1. Ve al servicio en Render Dashboard
2. Click en **"Environment"** en el menú lateral
3. Edita o agrega variables
4. Click en **"Save Changes"**

---

## ✅ PASO 4: Verificar el despliegue

### 4.1 Obtener las URLs

Después del despliegue exitoso, obtendrás URLs como:

- **API Gateway**: `https://microservicio-gateway.onrender.com`
- **User Service**: `https://microservicio-users.onrender.com`

### 4.2 Probar los servicios

#### Health Checks

```bash
# Gateway
curl https://microservicio-gateway.onrender.com/health

# User Service
curl https://microservicio-users.onrender.com/health
```

#### Crear un usuario

```bash
curl -X POST https://microservicio-gateway.onrender.com/api/users \
  -H "Content-Type: application/json" \
  -d '{"name": "Test User", "email": "test@example.com"}'
```

#### Obtener usuarios

```bash
curl https://microservicio-gateway.onrender.com/api/users
```

### 4.3 Ver documentación Swagger

- **Gateway Docs**: `https://microservicio-gateway.onrender.com/docs`
- **User Service Docs**: `https://microservicio-users.onrender.com/docs`

---

## 🔍 PASO 5: Monitoreo y Logs

### Ver logs en tiempo real

1. Ve a Render Dashboard
2. Selecciona un servicio
3. Click en **"Logs"** en el menú lateral
4. Verás los logs en tiempo real

### Ver métricas

1. En el dashboard del servicio
2. Click en **"Metrics"**
3. Verás CPU, memoria y tráfico

---

## 🎯 URLs para Postman

Una vez desplegado, usa estas URLs en Postman:

### API Gateway (Recomendado)

**Base URL**: `https://microservicio-gateway.onrender.com`

- `GET` `/health` - Health check
- `GET` `/api/users` - Obtener todos los usuarios
- `POST` `/api/users` - Crear usuario
- `GET` `/api/users/{id}` - Obtener usuario por ID
- `PUT` `/api/users/{id}` - Actualizar usuario
- `DELETE` `/api/users/{id}` - Eliminar usuario

### User Service (Directo)

**Base URL**: `https://microservicio-users.onrender.com`

- `GET` `/health` - Health check
- `GET` `/users` - Obtener todos los usuarios
- `POST` `/users` - Crear usuario

---

## ⚠️ Limitaciones del Plan Free de Render

### 1. Spin Down (Suspensión)
- Los servicios se **duermen** después de **15 minutos** de inactividad
- La primera request después de dormir tarda **30-60 segundos** en responder
- **Solución**: Usar un servicio de "ping" o actualizar al plan pago

### 2. Pérdida de datos SQLite
- El archivo `.db` se encuentra en disco **efímero**
- Se **pierde** en cada redespliegue o reinicio
- **Solución para producción**: Migrar a PostgreSQL (incluido gratis en Render)

### 3. Horas mensuales limitadas
- **750 horas/mes** para todos tus servicios Free
- 2 servicios = ~15 días de uptime continuo
- **Solución**: Detener servicios cuando no los uses o plan pago

### 4. Build time
- **30 segundos** máximo de build time en plan Free
- Nuestro proyecto está optimizado para esto

---

## 🔄 PASO 6: Actualizar el código

Cuando hagas cambios en tu código:

```bash
# Hacer cambios en el código
# ...

# Agregar cambios
git add .

# Commit
git commit -m "Descripción de los cambios"

# Push a GitHub
git push origin main
```

**Render automáticamente detectará los cambios y redesplegará los servicios.**

---

## 🐛 Troubleshooting

### Problema: "Application failed to respond"

**Solución:**
1. Verifica los logs en Render Dashboard
2. Asegúrate de que `$PORT` se usa en el start command
3. Verifica que las dependencias están en `requirements.txt`

### Problema: "Service unavailable" entre servicios

**Solución:**
1. Verifica que `USER_SERVICE_URL` tenga el valor correcto
2. Debe ser solo el dominio: `microservicio-users.onrender.com`
3. **NO** incluir `https://`
4. Usar puerto `443` para HTTPS

### Problema: Database se borra al reiniciar

**Respuesta:** Es comportamiento normal del plan Free con SQLite.

**Soluciones:**
- **Desarrollo/Testing**: Está bien, es temporal
- **Producción**: Migrar a PostgreSQL de Render (gratis)

### Problema: Primera request muy lenta

**Respuesta:** El servicio estaba "dormido" (spin down del plan Free).

**Soluciones:**
- Esperar 30-60 segundos
- Usar un servicio de "keep-alive"
- Actualizar a plan pago ($7/mes por servicio)

---

## 📚 Recursos Adicionales

### Documentación oficial
- 📖 [Render Docs](https://render.com/docs)
- 📖 [FastAPI Docs](https://fastapi.tiangolo.com)
- 📖 [SQLite Docs](https://www.sqlite.org/docs.html)

### Monitoreo
- 🔍 Ver logs: Render Dashboard → Servicio → Logs
- 📊 Ver métricas: Render Dashboard → Servicio → Metrics
- 🔔 Configurar alertas: Settings → Notifications

---

## ✨ Resumen de archivos creados

Tu proyecto ahora incluye:

- ✅ `render.yaml` - Configuración de Render Blueprint
- ✅ `.renderignore` - Archivos a ignorar en Render
- ✅ `.gitignore` - Archivos a ignorar en Git
- ✅ `user_service/main.py` - Actualizado con SQLite
- ✅ `api_gateway/main.py` - Actualizado con variables de entorno
- ✅ `requirements.txt` - Actualizado con email-validator

**¡Todo listo para desplegar en Render!** 🎉

---

## 🎓 Próximos pasos recomendados

1. ✅ Subir código a GitHub
2. ✅ Crear servicios en Render
3. ✅ Probar con Postman usando las URLs de producción
4. 📝 Documentar las URLs en tu README
5. 🔐 Considerar agregar autenticación (JWT)
6. 💾 Migrar a PostgreSQL para persistencia real

