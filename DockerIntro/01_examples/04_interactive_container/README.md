# Ejecutar un Contenedor Interactivo

## Descripción
Entrar a la terminal de un contenedor.
* `-i`: Interactivo (mantiene STDIN abierto).
* `-t`: Asigna una pseudo-TTY (terminal).
* Te deja dentro de la consola de Alpine. Escribe `exit` para salir.

## Cómo ejecutar
```bash
docker run -it alpine /bin/sh
```
