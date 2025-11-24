# 🧨 IMPORTANTE antes de borrar

Volúmenes → sí se pueden borrar desde Docker.

Bind mounts → NO se borran desde Docker, porque son carpetas reales del host.

# 🧹 1. Eliminar TODOS los volúmenes no usados

Esto borra solo los volúmenes que no estén usados por ningún contenedor:

```bash
docker volume prune
```

Te pedirá confirmación (y esta es la forma segura).

# 💣 2. Eliminar un volumen específico

Primero lista:
```bash
docker volume ls
```

Después:
```bash
docker volume rm NOMBRE_DEL_VOLUME
```

Ejemplo:
```bash
docker volume rm mi_volumen
```

# ⚠️ 3. Eliminar volúmenes asociados a contenedores

Si el contenedor sigue vivo, no te dejará borrar el volumen.

Primero elimina el contenedor:
```bash
docker rm -f nombre_contenedor
```

Luego:
```bash
docker volume rm nombre_volume
```

# 🔥 4. Eliminar TODOS los volúmenes del sistema (incluidos los usados)

⚠️ PELIGROSO, BORRA TODO.

```bash
docker volume rm $(docker volume ls -q)
```

# 🗂 5. Eliminar los bind mounts (explicación importante)

Un bind mount NO es un volumen, es una carpeta del host que Docker solo "monta".

Por ejemplo si hiciste:

```bash
docker run -v /home/michel/proyecto:/app alpine
```

El bind mount es:

```bash 
/home/michel/proyecto
```


👉 Eso NO se borra con Docker, porque es una carpeta de tu computadora.

Para eliminarlo:

```bash
rm -rf /home/michel/proyecto
```

⚠️ Cuidado: esto borra tu carpeta real del host.

# 🧹 6. Eliminar contenedores junto con sus volúmenes

Si un volumen fue creado con -v NOMBRE:/ruta, puedes eliminarlo junto con el contenedor:

```bash
docker rm -v nombre_contenedor
```

# 🧨 7. Eliminar TODO lo no usado (volúmenes, imágenes, contenedores)

Comando destructor, úsalo con cuidado:

```bash
docker system prune -a --volumes
```

Esto borra:

- Contenedores detenidos
- Imágenes no usadas
- Volúmenes no usados
- Redes no usadas

