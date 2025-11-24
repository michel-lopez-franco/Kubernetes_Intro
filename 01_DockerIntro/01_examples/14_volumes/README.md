# Volúmenes (Persistencia de Datos)

## Descripción
Crea un volumen llamado `mi_volumen` y lo monta en `/data`. El archivo creado persistirá aunque borres el contenedor.

## Cómo ejecutar
```bash
docker run -v mi_volumen:/data alpine touch /data/archivo.txt
```


# Regla de oro

**Producción** → Usa volúmenes (más seguros, portables, manejados por Docker)

**Desarrollo** → Usa bind mounts (cambios en tu código se reflejan al instante)


# ✅ 1. Volumen (Docker Volume)

Son directorios administrados por Docker, ubicados generalmente en:

```bash
/var/lib/docker/volumes/
```

Docker los maneja completamente:

- Los crea
- Los monta
- Los guarda aunque borres el contenedor

Son ideales para datos persistentes

# 📦 1. Crear un volumen

```bash
docker volume create mi_volumen
docker run -v mi_volumen:/data alpine touch /data/archivo.txt
```

Recuerda que el archivo se creó en el volumen, no en el contenedor.

```bash
docker run -it alpine ls /data
```
Va a fallar, porque el contenedor no tiene el volumen montado. 

```bash
docker run -it -v mi_volumen:/data alpine ls /data
docker run -it -v mi_volumen:/data alpine sh
```

en dos terminales:

```bash
docker run -it -v mi_volumen:/data alpine sh
docker run -it -v mi_volumen:/data alpine sh
```
