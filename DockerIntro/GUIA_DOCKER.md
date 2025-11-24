# Guía de Aprendizaje de Docker

Esta guía te llevará desde los conceptos básicos hasta ejemplos prácticos para entender Docker. Hemos preparado 20 ejemplos progresivos.

## Introducción
Docker es una plataforma que permite empaquetar aplicaciones y sus dependencias en "contenedores", asegurando que funcionen igual en cualquier entorno.

---

## Los 20 Ejemplos Prácticos

### 1. Hola Mundo (Hello World)
El clásico primer paso. Verifica que tu instalación de Docker funciona correctamente.
```bash
docker run hello-world
```
**Descripción:** Descarga una imagen de prueba, ejecuta un contenedor que imprime un mensaje y luego se detiene.

### 2. Descargar una Imagen (Pull)
Antes de ejecutar, a veces quieres solo descargar la imagen.
```bash
docker pull alpine
```
**Descripción:** Descarga la imagen `alpine` (una distribución Linux muy ligera) desde Docker Hub a tu máquina local sin ejecutarla.

### 3. Listar Imágenes Locales
Ver qué imágenes tienes descargadas.
```bash
docker images
```
**Descripción:** Muestra una lista de todas las imágenes almacenadas en tu disco, con su tamaño y ID.

### 4. Ejecutar un Contenedor Interactivo
Entrar a la terminal de un contenedor.
```bash
docker run -it alpine /bin/sh
```
**Descripción:**
*   `-i`: Interactivo (mantiene STDIN abierto).
*   `-t`: Asigna una pseudo-TTY (terminal).
*   Te deja dentro de la consola de Alpine. Escribe `exit` para salir.

### 5. Contenedores en Segundo Plano (Detached)
Ejecutar un servidor web sin bloquear tu terminal.
```bash
docker run -d -p 8080:80 nginx
```
**Descripción:**
*   `-d`: Detached (corre en el fondo).
*   `-p 8080:80`: Mapea el puerto 8080 de tu máquina al 80 del contenedor.
*   Abre `http://localhost:8080` en tu navegador para ver Nginx.

### 6. Listar Contenedores en Ejecución
Ver qué está corriendo actualmente.
```bash
docker ps
```
**Descripción:** Muestra los contenedores activos, sus IDs, puertos y nombres.

### 7. Listar Todos los Contenedores (Incluidos los detenidos)
Ver historial de lo que corriste.
```bash
docker ps -a
```
**Descripción:** Muestra contenedores que están corriendo y los que ya terminaron (como el `hello-world` del ejemplo 1).

### 8. Detener un Contenedor
Parar el servidor Nginx que iniciamos.
```bash
# Primero obtén el ID o nombre con 'docker ps'
docker stop <container_id_o_nombre>
```
**Descripción:** Envía una señal SIGTERM al contenedor para que se apague ordenadamente.

### 9. Eliminar un Contenedor
Borrar contenedores viejos para liberar espacio.
```bash
docker rm <container_id_o_nombre>
```
**Descripción:** Elimina el contenedor. Si está corriendo, usa `docker rm -f` o detenlo primero.

### 10. Asignar Nombre a un Contenedor
Facilita la gestión usando nombres en lugar de IDs aleatorios.
```bash
docker run --name mi-servidor-web -d nginx
```
**Descripción:** Crea un contenedor llamado `mi-servidor-web`. Ahora puedes hacer `docker stop mi-servidor-web`.

### 11. Ver Logs del Contenedor
Útil para depurar aplicaciones en segundo plano.
```bash
docker logs mi-servidor-web
```
**Descripción:** Muestra la salida estándar (STDOUT/STDERR) del contenedor.

### 12. Ejecutar Comandos en un Contenedor Activo
Entrar a un contenedor que ya está corriendo.
```bash
docker exec -it mi-servidor-web bash
```
**Descripción:** Abre una nueva terminal dentro del contenedor `mi-servidor-web` sin detenerlo.

### 13. Variables de Entorno
Pasar configuración al contenedor.
```bash
docker run -e MI_VARIABLE="Hola Docker" alpine env
```
**Descripción:** `-e` define variables de entorno dentro del contenedor. Este ejemplo imprime las variables y verás `MI_VARIABLE`.

### 14. Volúmenes (Persistencia de Datos)
Guardar datos fuera del contenedor para que no se pierdan al borrarlo.
```bash
docker run -v mi_volumen:/data alpine touch /data/archivo.txt
```
**Descripción:** Crea un volumen llamado `mi_volumen` y lo monta en `/data`. El archivo creado persistirá aunque borres el contenedor.

### 15. Bind Mounts (Montar carpetas locales)
Usar archivos de tu computadora dentro del contenedor (ideal para desarrollo).
```bash
docker run -v $(pwd):/app alpine ls /app
```
**Descripción:** Monta el directorio actual (`pwd`) en la carpeta `/app` del contenedor.

### 16. Crear un Dockerfile Básico
Definir tu propia imagen. Crea un archivo llamado `Dockerfile`:
```dockerfile
FROM alpine
RUN echo "Construyendo mi imagen..." > /mensaje.txt
CMD ["cat", "/mensaje.txt"]
```
**Descripción:**
*   `FROM`: Imagen base.
*   `RUN`: Ejecuta comandos al construir.
*   `CMD`: Comando por defecto al correr.

### 17. Construir una Imagen (Build)
Convertir el Dockerfile en una imagen utilizable.
```bash
docker build -t mi-primera-imagen .
```
**Descripción:** `-t` le da un nombre (tag). El `.` indica que el Dockerfile está en el directorio actual.

### 18. Copiar Archivos (COPY)
Meter código fuente en la imagen. En el `Dockerfile`:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY . .
CMD ["python", "app.py"]
```
**Descripción:** `COPY . .` copia todo el contenido de tu carpeta actual a `/app` dentro de la imagen.

### 19. Redes en Docker (Networks)
Conectar contenedores entre sí.
```bash
docker network create mi-red
docker run --name db --network mi-red mongo
docker run --name app --network mi-red mi-primera-imagen
```
**Descripción:** Crea una red privada. Los contenedores en la misma red pueden hablarse usando sus nombres (ej. `ping db`).

### 20. Docker Compose (Orquestación Simple)
Correr múltiples contenedores con un solo archivo. Crea `docker-compose.yml`:
```yaml
version: '3'
services:
  web:
    image: nginx
    ports:
      - "80:80"
  db:
    image: redis
```
Ejecutar con:
```bash
docker-compose up -d
```
**Descripción:** Define y corre una aplicación multi-contenedor (Nginx + Redis) con un solo comando.
