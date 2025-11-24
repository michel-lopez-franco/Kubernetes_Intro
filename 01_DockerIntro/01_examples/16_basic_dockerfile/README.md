# Crear un Dockerfile Básico

## Descripción
Definir tu propia imagen.

Contenido del Dockerfile:
```dockerfile
FROM alpine
RUN echo "Construyendo mi imagen..." > /mensaje.txt
CMD ["cat", "/mensaje.txt"]
```


## Cómo construir
```bash
docker build .
```

## Cómo ejecutar
```bash
docker run <image ID>
```