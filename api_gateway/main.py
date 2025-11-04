import os
import httpx
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse

app = FastAPI(title="API Gateway", version="1.0.0")

# Configuración dinámica de servicios desde variables de entorno
USER_SERVICE_HOST = os.getenv("USER_SERVICE_URL", "user_service")
USER_SERVICE_PORT = os.getenv("USER_SERVICE_PORT", "8001")
USER_SERVICE_PROTOCOL = "https" if USER_SERVICE_PORT == "443" else "http"

SERVICES = {
    "users": f"{USER_SERVICE_PROTOCOL}://{USER_SERVICE_HOST}"
}

# Cliente HTTP para comunicación con microservicios
client = httpx.AsyncClient(timeout=30.0)

@app.get("/")
def read_root():
    return {
        "message": "API Gateway is running",
        "services": list(SERVICES.keys()),
        "endpoints": {
            "users": "/api/users/*"
        },
        "configuration": SERVICES
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "api_gateway"}

@app.api_route("/api/users/{path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
async def proxy_users(path: str, request: Request):
    """
    Proxy para el servicio de usuarios
    """
    service_url = SERVICES["users"]
    target_url = f"{service_url}/users/{path}" if path else f"{service_url}/users"

    try:
        # Obtener el body si existe
        body = None
        if request.method in ["POST", "PUT", "PATCH"]:
            body = await request.body()

        # Reenviar la petición al microservicio
        response = await client.request(
            method=request.method,
            url=target_url,
            content=body,
            headers={"Content-Type": "application/json"}
        )

        return JSONResponse(
            content=response.json() if response.text else {},
            status_code=response.status_code
        )

    except httpx.RequestError as e:
        raise HTTPException(
            status_code=503,
            detail=f"Service unavailable: {str(e)}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {str(e)}"
        )

@app.get("/api/users")
async def get_all_users():
    """
    Obtener todos los usuarios
    """
    service_url = SERVICES["users"]
    target_url = f"{service_url}/users"

    try:
        response = await client.get(target_url)
        return JSONResponse(
            content=response.json(),
            status_code=response.status_code
        )
    except httpx.RequestError as e:
        raise HTTPException(
            status_code=503,
            detail=f"Service unavailable: {str(e)}"
        )

@app.post("/api/users")
async def create_user(request: Request):
    """
    Crear un nuevo usuario
    """
    service_url = SERVICES["users"]
    target_url = f"{service_url}/users"

    try:
        body = await request.body()
        response = await client.post(
            target_url,
            content=body,
            headers={"Content-Type": "application/json"}
        )
        return JSONResponse(
            content=response.json(),
            status_code=response.status_code
        )
    except httpx.RequestError as e:
        raise HTTPException(
            status_code=503,
            detail=f"Service unavailable: {str(e)}"
        )

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)

