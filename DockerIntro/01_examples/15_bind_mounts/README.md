# Bind Mounts (Montar carpetas locales)

## Descripción
Monta el directorio actual (`pwd`) en la carpeta `/app` del contenedor. Ideal para desarrollo.

## Cómo ejecutar
```bash
docker run -v $(pwd):/app alpine ls /app
```



# 🔶 2. Bind Mount (mount)

Un mount puede ser varias cosas, pero cuando alguien dice “mount” en Docker normalmente se refiere a bind mount, que es:

📌 Montar una carpeta de tu host directamente dentro del contenedor.

No lo administra Docker:

- Es un directorio real de tu máquina
- Su ruta absoluta importa

Ideal para desarrollo (código en vivo)

Ejemplo:
```bash
docker run -d -v /home/michel/proyecto:/app alpine
```

O bien con la sintaxis moderna:
```bash
docker run -d --mount type=bind,source=/home/michel/proyecto,target=/app alpine
```

👉 Aquí NO es un volumen, es un directorio del host.