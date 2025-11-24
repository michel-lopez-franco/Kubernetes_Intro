# Asignar Nombre a un Contenedor

## Descripción
Crea un contenedor llamado `mi-servidor-web`. Ahora puedes hacer `docker stop mi-servidor-web`.

## Cómo ejecutar
```bash
docker run --name mi-servidor-web -d nginx
```

## Comandos para verificar
```bash
docker ps
docker exec -it mi-servidor-web sh
```