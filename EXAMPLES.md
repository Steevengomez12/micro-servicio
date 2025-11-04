# 🎯 Guía de Pruebas con Postman

## 📋 Requisitos previos
1. ✅ Tener instalado [Postman](https://www.postman.com/downloads/)
2. ✅ Tener los servicios corriendo con `start.bat` o `docker-compose up --build`

---

## 🚀 Inicio Rápido

### Paso 1: Iniciar los servicios
```bash
# En Windows, doble click en:
start.bat

# O en terminal:
docker-compose up --build
```

**Espera a ver estos mensajes:**
```
api_gateway    | INFO: Application startup complete.
user_service   | INFO: Application startup complete.
```

### Paso 2: Importar la colección de Postman

1. **Abrir Postman**
2. **Click en "Import"** (botón superior izquierdo)
3. **Arrastrar o seleccionar:** `Microservicio_Postman_Collection.json`
4. **Click en "Import"**
5. La colección aparecerá en el panel izquierdo

### Paso 3: Verificar que todo funciona

Ejecuta estos endpoints en orden:

#### ✅ Health Check - Gateway
- **Request:** `GET http://localhost:8000/health`
- **Click:** "Send"
- **Respuesta esperada:**
```json
{
  "status": "healthy",
  "service": "api_gateway"
}
```

#### ✅ Health Check - User Service
- **Request:** `GET http://localhost:8001/health`
- **Click:** "Send"
- **Respuesta esperada:**
```json
{
  "status": "healthy",
  "service": "user_service"
}
```

---

## 📝 Escenario 1: Gestión Básica de Usuarios

### 1️⃣ Crear tu primer usuario

**En Postman:**
1. Selecciona: **"Create User"**
2. Verifica el body JSON (pestaña "Body" → "raw" → "JSON"):
```json
{
  "name": "Juan Pérez",
  "email": "juan@example.com"
}
```
3. **Click en "Send"**

**Respuesta esperada (Status: 201 Created):**
```json
{
  "id": 1,
  "name": "Juan Pérez",
  "email": "juan@example.com",
  "created_at": "2025-11-04T10:30:00.123456"
}
```

### 2️⃣ Obtener todos los usuarios

**En Postman:**
1. Selecciona: **"Get All Users"**
2. **Click en "Send"**

**Respuesta esperada:**
```json
[
  {
    "id": 1,
    "name": "Juan Pérez",
    "email": "juan@example.com",
    "created_at": "2025-11-04T10:30:00.123456"
  }
]
```

### 3️⃣ Obtener un usuario específico

**En Postman:**
1. Selecciona: **"Get User by ID"**
2. Modifica la URL si es necesario: `http://localhost:8000/api/users/1`
3. **Click en "Send"**

**Respuesta esperada:**
```json
{
  "id": 1,
  "name": "Juan Pérez",
  "email": "juan@example.com",
  "created_at": "2025-11-04T10:30:00.123456"
}
```

### 4️⃣ Actualizar un usuario

**En Postman:**
1. Selecciona: **"Update User"**
2. Verifica la URL: `http://localhost:8000/api/users/1`
3. Modifica el body JSON:
```json
{
  "name": "Juan Pérez Actualizado",
  "email": "juan.nuevo@example.com"
}
```
4. **Click en "Send"**

**Respuesta esperada (Status: 200 OK):**
```json
{
  "id": 1,
  "name": "Juan Pérez Actualizado",
  "email": "juan.nuevo@example.com",
  "created_at": "2025-11-04T10:30:00.123456"
}
```

### 5️⃣ Eliminar un usuario

**En Postman:**
1. Selecciona: **"Delete User"**
2. Verifica la URL: `http://localhost:8000/api/users/1`
3. **Click en "Send"**

**Respuesta esperada (Status: 200 OK):**
```json
{
  "message": "User deleted successfully",
  "user_id": 1
}
```

---

## 📊 Escenario 2: Crear múltiples usuarios

### Crear varios usuarios en secuencia

**Usuario 1: Maria Garcia**
1. Selecciona: **"Create User"**
2. Body:
```json
{
  "name": "Maria Garcia",
  "email": "maria@example.com"
}
```
3. **Send** → Deberías recibir `id: 1`

**Usuario 2: Carlos Lopez**
1. Mantente en **"Create User"**
2. Modifica el body:
```json
{
  "name": "Carlos Lopez",
  "email": "carlos@example.com"
}
```
3. **Send** → Deberías recibir `id: 2`

**Usuario 3: Ana Martinez**
1. Mantente en **"Create User"**
2. Modifica el body:
```json
{
  "name": "Ana Martinez",
  "email": "ana@example.com"
}
```
3. **Send** → Deberías recibir `id: 3`

### Verificar todos los usuarios creados

1. Selecciona: **"Get All Users"**
2. **Click en "Send"**
3. Deberías ver los 3 usuarios en la respuesta

---

## 🔍 Escenario 3: Pruebas de error

### 1️⃣ Usuario no encontrado (404)

**En Postman:**
1. Selecciona: **"Get User by ID"**
2. Modifica la URL a: `http://localhost:8000/api/users/999`
3. **Send**

**Respuesta esperada (Status: 404 Not Found):**
```json
{
  "detail": "User not found"
}
```

### 2️⃣ Datos incompletos (422)

**En Postman:**
1. Selecciona: **"Create User"**
2. Envía un body incompleto:
```json
{
  "name": "Usuario sin email"
}
```
3. **Send**

**Respuesta esperada (Status: 422 Unprocessable Entity):**
```json
{
  "detail": [
    {
      "loc": ["body", "email"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

### 3️⃣ Actualizar usuario inexistente (404)

**En Postman:**
1. Selecciona: **"Update User"**
2. Modifica la URL a: `http://localhost:8000/api/users/999`
3. Body válido:
```json
{
  "name": "Test",
  "email": "test@example.com"
}
```
4. **Send**

**Respuesta esperada (Status: 404 Not Found):**
```json
{
  "detail": "User not found"
}
```

---

## 🎯 Escenario 4: Flujo de trabajo completo (CRUD)

Ejecuta estos pasos en orden para un flujo completo:

### Secuencia de pruebas recomendada:

1. **✅ Health Check - Gateway** → Verificar que el gateway funciona
2. **✅ Health Check - User Service** → Verificar que el servicio funciona
3. **➕ Create User** (Juan) → Crear primer usuario
4. **➕ Create User** (Maria) → Crear segundo usuario (modifica el body)
5. **➕ Create User** (Carlos) → Crear tercer usuario (modifica el body)
6. **📋 Get All Users** → Ver todos los usuarios (deberías ver 3)
7. **🔍 Get User by ID** (id: 1) → Ver usuario específico
8. **✏️ Update User** (id: 1) → Actualizar el primer usuario
9. **🔍 Get User by ID** (id: 1) → Verificar la actualización
10. **🗑️ Delete User** (id: 2) → Eliminar el segundo usuario
11. **📋 Get All Users** → Verificar que quedan 2 usuarios

---

## 💡 Tips para usar Postman

### Tip 1: Variables de entorno

Crea variables para no cambiar URLs manualmente:

1. **Click en el ícono de ojo** (👁️) arriba a la derecha
2. **Click en "Add"** para crear un nuevo entorno
3. **Crea estas variables:**
   - `base_url` = `http://localhost:8000`
   - `user_id` = `1`

4. **Usa las variables en tus requests:**
   - `{{base_url}}/api/users`
   - `{{base_url}}/api/users/{{user_id}}`

### Tip 2: Guardar respuestas

- Después de hacer una request, **click en "Save Response"**
- Útil para comparar cambios

### Tip 3: Ver el código generado

1. **Click en el botón "Code"** (</> símbolo)
2. Selecciona tu lenguaje favorito (Python, JavaScript, C#, etc.)
3. **Copia el código** para integrarlo en tu aplicación

### Tip 4: Tests automáticos

Agrega tests en la pestaña "Tests" para automatizar validaciones:

```javascript
// Verificar status code
pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});

// Verificar que la respuesta tiene un campo
pm.test("Response has name", function () {
    var jsonData = pm.response.json();
    pm.expect(jsonData).to.have.property('name');
});
```

### Tip 5: Colecciones y Runners

1. **Click derecho** en la colección
2. Selecciona **"Run collection"**
3. **Ejecuta todos los tests** en secuencia automáticamente

---

## 🎓 Ejercicios Prácticos

### Ejercicio 1: CRUD Completo (15 minutos)
1. Crea 5 usuarios con diferentes nombres y emails
2. Lista todos los usuarios
3. Actualiza 2 usuarios
4. Elimina 1 usuario
5. Verifica que quedaron 4 usuarios

### Ejercicio 2: Manejo de errores (10 minutos)
1. Intenta obtener un usuario con ID 999
2. Intenta crear un usuario sin email
3. Intenta crear un usuario sin name
4. Intenta actualizar un usuario inexistente
5. Verifica que recibes los errores apropiados

### Ejercicio 3: Performance (5 minutos)
1. Crea 10 usuarios
2. Mide el tiempo de respuesta en la pestaña de Postman
3. Compara el tiempo entre acceso al gateway (8000) vs directo (8001)

### Ejercicio 4: Validaciones (10 minutos)
1. Agrega tests automáticos en la pestaña "Tests"
2. Valida que cada respuesta tenga los campos correctos
3. Valida que los status codes sean los esperados
4. Ejecuta la colección completa con el Runner

---

## 📚 Endpoints Disponibles

### Gateway (puerto 8000)

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/` | Información del gateway |
| GET | `/health` | Estado del gateway |
| GET | `/api/users` | Obtener todos los usuarios |
| GET | `/api/users/{id}` | Obtener usuario por ID |
| POST | `/api/users` | Crear nuevo usuario |
| PUT | `/api/users/{id}` | Actualizar usuario |
| DELETE | `/api/users/{id}` | Eliminar usuario |

### User Service (puerto 8001)

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/` | Información del servicio |
| GET | `/health` | Estado del servicio |
| GET | `/users` | Obtener todos los usuarios |
| GET | `/users/{id}` | Obtener usuario por ID |
| POST | `/users` | Crear nuevo usuario |
| PUT | `/users/{id}` | Actualizar usuario |
| DELETE | `/users/{id}` | Eliminar usuario |

---

## 🔧 Troubleshooting

### Problema: "Could not get any response"
**Solución:**
1. Verifica que los servicios estén corriendo: `docker ps`
2. Reinicia los servicios: `docker-compose restart`

### Problema: "Connection refused"
**Solución:**
1. Verifica que usas el puerto correcto (8000 para gateway, 8001 para servicio)
2. Revisa los logs: `docker-compose logs`

### Problema: "404 Not Found"
**Solución:**
1. Verifica la URL (debe incluir `/api/` para el gateway)
2. Gateway: `http://localhost:8000/api/users`
3. Directo: `http://localhost:8001/users`

### Problema: Usuario no encontrado después de crearlo
**Solución:**
- Los usuarios se guardan en memoria
- Si reinicias los servicios, se pierden los datos
- Esto es normal en este entorno de desarrollo

---

## 🌟 Documentación Adicional

### Swagger UI (Alternativa a Postman)
Si prefieres usar la interfaz web:
- Gateway: http://localhost:8000/docs
- User Service: http://localhost:8001/docs

### Ver información del sistema
- Gateway info: http://localhost:8000/
- Service info: http://localhost:8001/

---

¡Ahora estás listo para probar tu microservicio con Postman! 🚀

**Próximos pasos recomendados:**
1. ✅ Completa el Ejercicio 1 para familiarizarte
2. ✅ Configura variables de entorno en Postman
3. ✅ Agrega tests automáticos a tus requests
4. ✅ Experimenta con diferentes escenarios de error

