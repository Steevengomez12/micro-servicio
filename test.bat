@echo off
echo ========================================
echo  Test de Microservicio
echo ========================================
echo.
echo Verificando servicios...
echo.

echo [1/5] Verificando API Gateway...
curl -s http://localhost:8000/health
echo.
echo.

echo [2/5] Verificando User Service...
curl -s http://localhost:8001/health
echo.
echo.

echo [3/5] Creando usuario de prueba...
curl -X POST http://localhost:8000/api/users -H "Content-Type: application/json" -d "{\"name\":\"Usuario Test\",\"email\":\"test@example.com\"}"
echo.
echo.

echo [4/5] Obteniendo todos los usuarios...
curl -s http://localhost:8000/api/users
echo.
echo.

echo [5/5] Test completado!
echo.
echo ========================================
echo  Visita http://localhost:8000/docs
echo  para la documentacion interactiva
echo ========================================
pause

