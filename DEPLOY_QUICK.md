# 🚀 Guía Rápida de Despliegue en Render

## ✅ Pre-requisitos Completados

Tu proyecto ya está listo para desplegar. Todos los archivos necesarios están configurados:

- ✅ `render.yaml` - Configuración de Render
- ✅ `user_service/main.py` - Con SQLite
- ✅ `api_gateway/main.py` - Con variables de entorno
- ✅ `requirements.txt` - Todas las dependencias
- ✅ `.gitignore` y `.renderignore` - Archivos a ignorar

---

## 📤 PASO 1: Subir a GitHub (5 minutos)

### Opción A: Usar el script automatizado

```bash
push_to_github.bat
```

Sigue las instrucciones en pantalla.

### Opción B: Manual

1. **Crear repositorio en GitHub:**
   - Ve a https://github.com/new
   - Nombre: `microservicio-users-api`
   - Tipo: Public o Private
   - NO marques ninguna casilla
   - Click "Create repository"

2. **Subir código:**

```bash
git init
git add .
git commit -m "Microservicio con SQLite listo para Render"
git remote add origin https://github.com/TU_USUARIO/microservicio-users-api.git
git branch -M main
git push -u origin main
```

**⚠️ Reemplaza `TU_USUARIO` con tu usuario de GitHub**

---

## 🌐 PASO 2: Desplegar en Render (10 minutos)

### 1. Ir a Render

1. Ve a https://dashboard.render.com/
2. Inicia sesión (o crea cuenta con GitHub)

### 2. Crear Blueprint

1. Click en **"New +"** (arriba a la derecha)
2. Selecciona **"Blueprint"**
3. Click en **"Connect a repository"**
4. Autoriza a Render en GitHub (si es necesario)
5. Busca y selecciona tu repositorio: `microservicio-users-api`
6. Click en **"Connect"**

### 3. Aplicar Configuración

Render detectará automáticamente el `render.yaml` y mostrará:

```
✅ microservicio-users (User Service)
✅ microservicio-gateway (API Gateway)
```

**Verificar configuración automática:**

| Servicio | Puerto | Comando de Inicio |
|----------|--------|-------------------|
| microservicio-users | 8001 | `uvicorn user_service.main:app --host 0.0.0.0 --port $PORT` |
| microservicio-gateway | 8000 | `uvicorn api_gateway.main:app --host 0.0.0.0 --port $PORT` |

7. Click en **"Apply"**
8. **Espera 5-10 minutos** mientras Render construye los servicios

---

## 📊 PASO 3: Obtener tus URLs de Producción

Una vez completado el despliegue, obtendrás URLs como:

- **API Gateway**: `https://microservicio-gateway.onrender.com`
- **User Service**: `https://microservicio-users.onrender.com`

### Ver las URLs:

1. En Render Dashboard
2. Click en cada servicio
3. La URL está en la parte superior

---

## 🧪 PASO 4: Probar tu API en Producción

### Opción A: Con cURL

```bash
# Health check
curl https://microservicio-gateway.onrender.com/health

# Crear usuario
curl -X POST https://microservicio-gateway.onrender.com/api/users \
  -H "Content-Type: application/json" \
  -d "{\"name\":\"Test User\",\"email\":\"test@example.com\"}"

# Ver usuarios
curl https://microservicio-gateway.onrender.com/api/users
```

### Opción B: Con Postman

1. Abre Postman
2. Cambia la base URL de:
   - `http://localhost:8000` 
   - A: `https://microservicio-gateway.onrender.com`
3. Ejecuta tus pruebas normalmente

### Opción C: Swagger UI

Abre en tu navegador:
```
https://microservicio-gateway.onrender.com/docs
```

---

## 🔐 Variables de Entorno (Ya Configuradas)

El archivo `render.yaml` ya configuró automáticamente:

### User Service:
- `PYTHON_VERSION`: 3.11.0
- `DATABASE_PATH`: `/opt/render/project/src/users.db`

### API Gateway:
- `PYTHON_VERSION`: 3.11.0
- `USER_SERVICE_URL`: (auto-conectado al User Service)
- `USER_SERVICE_PORT`: 443

**No necesitas configurar nada manualmente.**

---

## ⚠️ Importante: Limitaciones del Plan Free

### 1. Spin Down (Suspensión Automática)
- Los servicios se duermen después de **15 minutos sin uso**
- La primera request tarda **30-60 segundos** en "despertar"
- Es normal, no es un error

**Solución:**
- Espera pacientemente la primera vez
- Para mantenerlo activo: usa un servicio de ping o actualiza al plan pago

### 2. Base de Datos SQLite
- El archivo `.db` se pierde en cada **redespliegue**
- Los datos persisten mientras el servicio está corriendo
- Al hacer push a GitHub → Render redesplega → datos se pierden

**Para producción:**
- Migra a PostgreSQL (Render ofrece plan Free de PostgreSQL)
- O usa el plan pago de Render con disco persistente

### 3. Recursos Limitados
- Plan Free: 512 MB RAM, 0.1 CPU
- Suficiente para este microservicio

---

## 🔄 PASO 5: Actualizar tu Aplicación

Cuando hagas cambios:

```bash
# 1. Modificar código
# 2. Hacer commit
git add .
git commit -m "Descripción del cambio"

# 3. Push a GitHub
git push origin main

# 4. Render automáticamente redesplega
```

**Render detecta cambios en GitHub y redesplega automáticamente.**

Puedes ver el progreso en Render Dashboard → Servicio → Logs.

---

## 📊 Monitoreo

### Ver Logs en Tiempo Real

1. Render Dashboard
2. Click en un servicio (microservicio-users o microservicio-gateway)
3. Click en **"Logs"** en el menú lateral
4. Logs en tiempo real

### Ver Métricas

1. Click en el servicio
2. Click en **"Metrics"**
3. Verás: CPU, Memoria, Tráfico, Tiempo de respuesta

---

## 🐛 Troubleshooting

### Problema: "Application startup failed"

1. Ve a Render Dashboard → Servicio → Logs
2. Busca el error específico
3. Común: Dependencias faltantes en `requirements.txt`

**Solución:**
```bash
# Verificar que requirements.txt está completo
# Hacer push de nuevo
git add requirements.txt
git commit -m "Fix requirements"
git push origin main
```

### Problema: "Service Unavailable" entre servicios

**Causa:** El Gateway no puede conectarse al User Service.

**Solución:**
1. Verifica que ambos servicios están "Live" (verde) en Render
2. Espera a que terminen de iniciarse (~2 minutos)
3. El `render.yaml` ya configuró la conexión automáticamente

### Problema: Primera request muy lenta (30-60 segundos)

**Causa:** El servicio estaba "dormido" (spin down).

**Esto es normal en el plan Free.** Render despierta el servicio automáticamente.

**Soluciones:**
- Espera pacientemente
- Para mantenerlo activo: configura un "keep-alive" (ping cada 14 minutos)
- Plan pago ($7/mes) mantiene servicios siempre activos

### Problema: Datos se pierden al redesplegar

**Causa:** SQLite en disco efímero.

**Solución para producción:**
1. Migrar a PostgreSQL de Render (Free)
2. O usar plan pago con disco persistente
3. Para desarrollo/testing: Es aceptable

---

## ✅ Checklist Final

Antes de considerar completo:

- [ ] Código subido a GitHub
- [ ] Servicios desplegados en Render (ambos en estado "Live")
- [ ] Health checks responden correctamente
- [ ] Puedes crear un usuario de prueba
- [ ] Puedes obtener la lista de usuarios
- [ ] Documentación Swagger funciona
- [ ] URLs de producción guardadas

---

## 🎯 URLs Importantes

Reemplaza con tus URLs reales después del despliegue:

| Recurso | URL |
|---------|-----|
| **API Gateway** | `https://microservicio-gateway.onrender.com` |
| **User Service** | `https://microservicio-users.onrender.com` |
| **Gateway Docs** | `https://microservicio-gateway.onrender.com/docs` |
| **User Service Docs** | `https://microservicio-users.onrender.com/docs` |
| **GitHub Repo** | `https://github.com/TU_USUARIO/microservicio-users-api` |
| **Render Dashboard** | `https://dashboard.render.com` |

---

## 📚 Documentación de Referencia

- [Render Docs](https://render.com/docs)
- [FastAPI Docs](https://fastapi.tiangolo.com)
- [Postman](https://www.postman.com)

---

## 🎉 ¡Éxito!

Tu microservicio ahora está:
- ✅ En producción
- ✅ Con HTTPS automático
- ✅ Con dominio público
- ✅ Escalable
- ✅ Con CI/CD automático

**¡Comparte tu API con el mundo!** 🌍

---

**¿Necesitas ayuda?**
- Lee `DEPLOY_RENDER.md` para guía detallada
- Lee `EXAMPLES.md` para pruebas con Postman
- Revisa los logs en Render Dashboard

