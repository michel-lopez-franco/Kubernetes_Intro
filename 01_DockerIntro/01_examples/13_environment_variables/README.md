# Variables de Entorno

## Descripción
Pasar configuración al contenedor. `-e` define variables de entorno. Este ejemplo imprime las variables y verás `MI_VARIABLE`.

## Cómo ejecutar
```bash
docker run -e MI_VARIABLE="Hola Docker" alpine env
```

Docker sí pasó la variable al contenedor.

Pero ojo:
Ese comando ejecuta el contenedor y directamente imprime env.
El contenedor termina en cuanto termina de imprimir.

✔️ La variable existe
✔️ Pero solo en ese contenedor y esa ejecución



```bash
docker run -it -e MI_VARIABLE="Hola Docker" alpine sh
env
```