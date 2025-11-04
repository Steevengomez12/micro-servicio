# ✅ Guía de Verificación de Servicios

## 🚀 Estado Actual: SERVICIOS CORRIENDO ✅

Los servicios se iniciaron correctamente. Aquí está la información:

### 📦 Contenedores en ejecución:
- **API Gateway**: puerto 8000 (http://localhost:8000)
- **User Service**: puerto 8001 (http://localhost:8001)

### 🔍 Verificación rápida

#### 1. Ver contenedores corriendo:
```bash
docker ps
```

#### 2. Ver logs en tiempo real:
```bash
docker-compose logs -f
```

#### 3. Probar endpoints de salud:
```bash
# Gateway
curl http://localhost:8000/health

# User Service
curl http://localhost:8001/health
```

### 🌐 URLs importantes:

- **Swagger UI Gateway**: http://localhost:8000/docs
- **Swagger UI User Service**: http://localhost:8001/docs
- **Gateway Health**: http://localhost:8000/health
- **User Service Health**: http://localhost:8001/health
- **Gateway Info**: http://localhost:8000/
- **User Service Info**: http://localhost:8001/

### 🎯 Primeros pasos con Postman:

1. **Abrir Postman**
2. **Importar**: `Microservicio_Postman_Collection.json`
3. **Ejecutar**: "Health Check - Gateway" para verificar

### ⚠️ Si los servicios no responden:

```bash
# Reiniciar servicios
docker-compose restart

# Ver logs de un servicio específico
docker-compose logs api_gateway
docker-compose logs user_service

# Reconstruir todo desde cero
docker-compose down
docker-compose up --build
```

### 🛑 Detener servicios:

```bash
# Detener sin eliminar
docker-compose stop

# Detener y eliminar contenedores
docker-compose down

# O usar el script
stop.bat
```

### 📊 Monitoreo:

```bash
# Ver uso de recursos
docker stats

# Ver estado de contenedores
docker ps

# Ver todos los contenedores (incluyendo detenidos)
docker ps -a
```

### ✅ Todo está funcionando correctamente si ves:

1. ✅ `docker ps` muestra 2 contenedores (api_gateway y user_service)
2. ✅ Status: "Up X seconds (healthy)" o "(health: starting)"
3. ✅ Logs muestran: "Application startup complete"
4. ✅ Health endpoints responden con status 200

---

**¡Los servicios están listos para usar con Postman!** 🎉

Lee `EXAMPLES.md` para guías detalladas de uso.

