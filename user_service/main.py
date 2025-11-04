import os
import sqlite3
from contextlib import contextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from typing import List

app = FastAPI(title="User Service", version="1.0.0")

# Configuración de base de datos SQLite
DATABASE_PATH = os.getenv("DATABASE_PATH", "users.db")

# Modelos de datos
class UserCreate(BaseModel):
    name: str
    email: EmailStr

class User(BaseModel):
    id: int
    name: str
    email: str
    created_at: str

@contextmanager
def get_db():
    """Context manager para manejar conexiones a SQLite"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()

def init_db():
    """Inicializar la base de datos SQLite"""
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()

@app.on_event("startup")
async def startup_event():
    """Evento de inicio: crear la base de datos"""
    init_db()

@app.get("/")
def read_root():
    return {
        "message": "User Service is running",
        "service": "users",
        "database": DATABASE_PATH
    }

@app.get("/health")
def health_check():
    """Health check con verificación de base de datos"""
    try:
        with get_db() as conn:
            conn.execute("SELECT 1")
        return {
            "status": "healthy",
            "service": "user_service",
            "database": "connected"
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "service": "user_service",
            "error": str(e)
        }

@app.post("/users", response_model=User, status_code=201)
def create_user(user: UserCreate):
    """Crear un nuevo usuario"""
    try:
        with get_db() as conn:
            cursor = conn.execute(
                "INSERT INTO users (name, email) VALUES (?, ?)",
                (user.name, user.email)
            )
            conn.commit()
            user_id = cursor.lastrowid

            # Obtener el usuario creado
            cursor = conn.execute(
                "SELECT id, name, email, created_at FROM users WHERE id = ?",
                (user_id,)
            )
            row = cursor.fetchone()
            return dict(row)
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="Email already exists")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/users", response_model=List[User])
def get_users():
    """Obtener todos los usuarios"""
    with get_db() as conn:
        cursor = conn.execute(
            "SELECT id, name, email, created_at FROM users ORDER BY id"
        )
        users = [dict(row) for row in cursor.fetchall()]
        return users

@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    """Obtener un usuario por ID"""
    with get_db() as conn:
        cursor = conn.execute(
            "SELECT id, name, email, created_at FROM users WHERE id = ?",
            (user_id,)
        )
        user = cursor.fetchone()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return dict(user)

@app.put("/users/{user_id}", response_model=User)
def update_user(user_id: int, user: UserCreate):
    """Actualizar un usuario existente"""
    with get_db() as conn:
        # Verificar que el usuario existe
        cursor = conn.execute(
            "SELECT id FROM users WHERE id = ?",
            (user_id,)
        )
        if not cursor.fetchone():
            raise HTTPException(status_code=404, detail="User not found")

        try:
            # Actualizar usuario
            conn.execute(
                "UPDATE users SET name = ?, email = ? WHERE id = ?",
                (user.name, user.email, user_id)
            )
            conn.commit()

            # Obtener usuario actualizado
            cursor = conn.execute(
                "SELECT id, name, email, created_at FROM users WHERE id = ?",
                (user_id,)
            )
            row = cursor.fetchone()
            return dict(row)
        except sqlite3.IntegrityError:
            raise HTTPException(status_code=400, detail="Email already exists")

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    """Eliminar un usuario"""
    with get_db() as conn:
        # Verificar que el usuario existe
        cursor = conn.execute(
            "SELECT id FROM users WHERE id = ?",
            (user_id,)
        )
        if not cursor.fetchone():
            raise HTTPException(status_code=404, detail="User not found")

        # Eliminar usuario
        conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
        conn.commit()
        return {"message": "User deleted successfully", "user_id": user_id}

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8001))
    uvicorn.run(app, host="0.0.0.0", port=port)

