# Contenedores en Segundo Plano (Detached)

## Descripción
Ejecutar un servidor web sin bloquear tu terminal.
* `-d`: Detached (corre en el fondo).
* `-p 8080:80`: Mapea el puerto 8080 de tu máquina al 80 del contenedor.
* Abre `http://localhost:8080` en tu navegador para ver Nginx.

## Cómo ejecutar
```bash
docker run -d -p 8080:80 nginx
```
