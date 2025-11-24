# Redes en Docker: Ejemplos Prácticos

## 🍀 EJEMPLO 1 — Comunicación básica en una red creada por ti (bridge custom)

## Crear red:
```bash
docker network create mi-red


Contenedor 1 (DB):
docker run -d --name db --network mi-red mongo

Contenedor 2 (App):
docker run -d --name app --network mi-red alpine sleep 3600

Probar comunicación:
docker exec -it app sh
ping db
```

✔ Se resuelven por nombre
✔ Se ven entre sí
✔ NO están accesibles desde fuera sin exponer puertos

## 🍀 EJEMPLO 2 — Acceder a un contenedor desde el host (exposing ports)

```bash
docker run -d --name web --network mi-red -p 8080:80 nginx
```

Prueba desde navegador:

```bash
http://localhost:8080
```

Y desde otro contenedor:

```bash
docker exec -it app sh
wget web
```

## 🍀 EJEMPLO 3 — Crear dos redes y conectar un contenedor a ambas
Crear redes:

```bash
docker network create red1
docker network create red2
```

Contenedor en red1:

```bash
docker run -d --name servicio1 --network red1 alpine sleep 3600
```

Conectar ese contenedor a red2 también:

```bash
docker network connect red2 servicio1
```

Ver las interfaces dentro:

```bash
docker exec -it servicio1 ip addr
```


✔ Ahora servicio1 está en dos redes
✔ Puede hablar con contenedores de ambas redes

##🍀 EJEMPLO 4 — Contenedores sin red (driver none)

```bash
docker run -d --name aislado --network none alpine sleep 3600
```


Prueba:

```bash
docker exec -it aislado sh
ping google.com
```


❌ No funciona
✔ Contenedor totalmente aislado de internet y de otras redes

## 🍀 EJEMPLO 5 — driver=host (comparten red con Linux host)

(Solo funciona en Linux)

```bash
docker run -d --name rapido --network host nginx
```

Prueba desde el host:

```bash
http://localhost
```


✔ No necesita puertos
✔ Máximo performance
❌ Sin aislamiento de red

## 🍀 EJEMPLO 6 — Ver las redes y sus contenedores

```bash
docker network ls
docker network inspect mi-red
```

Te mostrará:

- IP de cada contenedor
- Driver
- Puertas de enlace
- Subred

## 🍀 EJEMPLO 7 — Crear una red bridge personalizada con subred elegida

```bash
docker network create \
  --subnet=192.168.50.0/24 \
  --gateway=192.168.50.1 \
  mi-red-50
```

Contenedor:

```bash
docker run -d --name app50 --network mi-red-50 alpine sleep 3600
```

Ver IP:

```bash
docker exec -it app50 ip addr
```

## 🍀 EJEMPLO 8 — Intentar comunicar contenedores en redes distintas (sin conectar)

```bash
docker network create redA
docker network create redB

docker run -d --name contA --network redA alpine sleep 3600
docker run -d --name contB --network redB alpine sleep 3600

docker exec -it contA ping contB
```

❌ No pueden comunicarse
✔ Cada red es aislada

## 🍀 EJEMPLO 9 — Conectar redes aisladas usando "network connect"

```bash
docker network connect redB contA
```

Prueba de nuevo:

```bash
docker exec -it contA ping contB
```


✔ Ahora sí pueden comunicarse

## 🍀 EJEMPLO 10 — Bind mount + red, para desarrollo

```bash
docker run -d \
  --name appdev \
  --network mi-red \
  -v $(pwd):/app \
  alpine sleep 3600
```

Dentro:

```bash
docker exec -it appdev sh
ls /app
```


✔ Puedes editar código en tu host
✔ Contenedor lo ve en tiempo real
✔ Conectado a otros contenedores por red

## 🍀 EJEMPLO 11 — Red tipo macvlan (contenedor con IP LAN real)

(ejemplo simplificado)

### ⚠️ Esta configuración depende de tu interfaz de red física (ej: eth0).


Crear red macvlan:

```bash
docker network create -d macvlan \
  --subnet=192.168.1.0/24 \
  --gateway=192.168.1.1 \
  -o parent=enp6s0 \
  mi-macvlan
```

Contenedor:

```bash
docker run -d --name camara --network mi-macvlan alpine sleep 3600
```

Ahora:

```bash
docker exec -it camara ip addr
docker inspect camara | grep -A5 "IPAddress"
```

```bash
docker exec -it camara ping google.com
```



✔ El contenedor tiene una IP LAN de tu casa
✔ Puedes acceder desde otra computadora


```bash
docker stop $(docker ps -a -q)
docker rm $(docker ps -a -q)
docker rmi -f $(docker images -q)
docker network rm $(docker network ls -q)
```