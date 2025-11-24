# Copiar Archivos (COPY)

## Descripción
Meter código fuente en la imagen.

Dockerfile:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY . .
CMD ["python", "app.py"]
```

## Cómo ejecutar
```bash
docker build -t mi-app-python . && docker run mi-app-python
```
