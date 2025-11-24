
# ✅ 1. Ver todos los volúmenes creados

```bash
docker volume ls
```

Esto muestra solo volúmenes, NO bind mounts.

# ✅ 2. Ver los volúmenes y bind mounts usados por un contenedor

Este es el comando más importante:

```bash
docker inspect NOMBRE_O_ID
```

Y para verlo más limpio:

```bash
docker inspect NOMBRE_O_ID --format='{{ json .Mounts }}' | jq
```


Si no tienes jq, puedes usar:

```bash
docker inspect NOMBRE_O_ID --format='{{ .Mounts }}'
```

"Type": "volume" → es un volumen de Docker

"Type": "bind" → es un bind mount (ruta del host)

"Source": "/path" → ruta del host (solo en bind)

"Destination" → ruta dentro del contenedor


# 🎯 3. Ver mounts activos del sistema (global)

Si quieres ver todos los mounts que Docker usa en tu máquina:

```bash
docker system df -v
```


Te muestra qué imágenes, contenedores y volúmenes están ocupando espacio.

🔥 Ejemplo claro de docker inspect

Si corres:

```bash
docker run -d \
  -v mi_vol:/data \
  -v /home/michel/proyecto:/app \
  --name test alpine sleep 1000
```

Luego haces:

```bash
docker inspect test | grep -A5 Mounts
```

Verás algo así:

```json
"Mounts": [
  {
    "Type": "volume",
    "Name": "mi_vol",
    "Destination": "/data"
  },
  {
    "Type": "bind",
    "Source": "/home/michel/proyecto",
    "Destination": "/app"
  }
]
```