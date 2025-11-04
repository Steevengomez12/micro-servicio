@echo off
echo ========================================
echo  Subir proyecto a GitHub
echo ========================================
echo.
echo IMPORTANTE: Asegurate de haber creado el repositorio en GitHub primero
echo URL: https://github.com/new
echo.
pause
echo.

echo Inicializando git...
git init

echo.
echo Agregando archivos...
git add .

echo.
echo Creando commit...
git commit -m "Initial commit: Microservicio con SQLite para Render"

echo.
echo AHORA NECESITAS:
echo 1. Copiar la URL de tu repositorio de GitHub
echo 2. Formato: https://github.com/TU_USUARIO/TU_REPO.git
echo.
set /p REPO_URL="Pega la URL de tu repositorio: "

echo.
echo Conectando con GitHub...
git remote add origin %REPO_URL%

echo.
echo Renombrando rama a main...
git branch -M main

echo.
echo Subiendo codigo a GitHub...
git push -u origin main

echo.
echo ========================================
echo  Codigo subido exitosamente!
echo ========================================
echo.
echo Proximos pasos:
echo 1. Ve a https://dashboard.render.com/
echo 2. Click en "New +" - "Blueprint"
echo 3. Conecta tu repositorio
echo 4. Click en "Apply"
echo.
echo Lee DEPLOY_RENDER.md para mas detalles
echo.
pause

