# Eliminar un Contenedor

## Descripción
Elimina el contenedor. Si está corriendo, usa `docker rm -f` o detenlo primero.

## Cómo ejecutar
```bash
docker rm <container_id_o_nombre>
```

## Comandos para eliminar todos los contenedores

```bash
# Detener todos los contenedores
docker stop $(docker ps -q)

# Eliminar todos los contenedores
docker rm $(docker ps -a -q)

# Eliminar todos los contenedores (sin confirmación)
docker container prune
docker container prune -f
```

## Comandos para eliminar todos las imágenes

```bash
docker rmi -f $(docker images -q)
docker image prune -a
docker image prune -a -f
docker image rm -f $(docker images -q)
```