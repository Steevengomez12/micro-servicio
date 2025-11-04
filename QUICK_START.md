# INSTRUCCIONES DE USO RÁPIDO

## 🚀 Inicio Rápido (3 pasos)

### 1. Iniciar los servicios
Ejecuta el archivo `start.bat` o en la terminal:
```bash
docker-compose up --build
```

### 2. Importar colección en Postman
1. Abrir Postman
2. Click en "Import"
3. Seleccionar el archivo: `Microservicio_Postman_Collection.json`

### 3. Probar los endpoints
En Postman, ejecutar en orden:
1. "Health Check - Gateway"
2. "Create User" (varias veces con diferentes datos)
3. "Get All Users"
4. "Get User by ID"
5. "Update User"
6. "Delete User"

## 📌 URLs de Acceso

- **API Gateway**: http://localhost:8000
- **API Gateway Docs (Swagger)**: http://localhost:8000/docs
- **User Service**: http://localhost:8001
- **User Service Docs (Swagger)**: http://localhost:8001/docs

## 🔍 Verificar que todo funciona

### Opción 1: Con navegador
- Abrir: http://localhost:8000/health
- Debe mostrar: `{"status":"healthy","service":"api_gateway"}`

### Opción 2: Con curl (PowerShell)
```powershell
curl http://localhost:8000/health
curl http://localhost:8001/health
```

### Opción 3: Con Postman
- Ejecutar "Health Check - Gateway"
- Ejecutar "Health Check - User Service"

## 📝 Ejemplo de prueba completa

### 1. Crear un usuario
```bash
curl -X POST http://localhost:8000/api/users -H "Content-Type: application/json" -d "{\"name\":\"Juan Perez\",\"email\":\"juan@example.com\"}"
```

### 2. Ver todos los usuarios
```bash
curl http://localhost:8000/api/users
```

### 3. Ver un usuario específico
```bash
curl http://localhost:8000/api/users/1
```

### 4. Actualizar un usuario
```bash
curl -X PUT http://localhost:8000/api/users/1 -H "Content-Type: application/json" -d "{\"name\":\"Juan Updated\",\"email\":\"juan.updated@example.com\"}"
```

### 5. Eliminar un usuario
```bash
curl -X DELETE http://localhost:8000/api/users/1
```

## 🛑 Detener los servicios

Ejecuta el archivo `stop.bat` o presiona `Ctrl+C` en la terminal y luego:
```bash
docker-compose down
```

## 📊 Ver logs de los servicios

```bash
docker-compose logs -f
```

O para un servicio específico:
```bash
docker-compose logs -f api_gateway
docker-compose logs -f user_service
```

## ❓ Problemas comunes

### Los puertos ya están en uso
Si los puertos 8000 o 8001 están ocupados, edita `docker-compose.yml`:
```yaml
ports:
  - "8080:8000"  # Cambiar 8000 por otro puerto disponible
```

### Docker no responde
1. Reiniciar Docker Desktop
2. Ejecutar: `docker-compose down`
3. Ejecutar: `docker-compose up --build`

### No se pueden crear usuarios
1. Verificar que ambos servicios estén corriendo: `docker ps`
2. Ver los logs: `docker-compose logs`
3. Verificar la red: `docker network ls`

## 📦 Estructura de datos

### Usuario (User)
```json
{
  "id": 1,
  "name": "Juan Pérez",
  "email": "juan.perez@example.com",
  "created_at": "2025-11-04T10:30:00"
}
```

## 🎯 Endpoints disponibles

### A través del API Gateway (Puerto 8000)
- GET `/api/users` - Lista todos los usuarios
- POST `/api/users` - Crea un usuario
- GET `/api/users/{id}` - Obtiene un usuario
- PUT `/api/users/{id}` - Actualiza un usuario
- DELETE `/api/users/{id}` - Elimina un usuario

### Directo al User Service (Puerto 8001)
- GET `/users` - Lista todos los usuarios
- POST `/users` - Crea un usuario
- GET `/users/{id}` - Obtiene un usuario
- PUT `/users/{id}` - Actualiza un usuario
- DELETE `/users/{id}` - Elimina un usuario

## 💡 Tip Pro
Usa la documentación interactiva de Swagger:
- http://localhost:8000/docs (API Gateway)
- http://localhost:8001/docs (User Service)

¡Ahí puedes probar todos los endpoints directamente desde el navegador!

