# Redes en Docker (Networks)

## Descripción
Conectar contenedores entre sí. Crea una red privada. Los contenedores en la misma red pueden hablarse usando sus nombres.

## Cómo ejecutar
```bash
docker network create mi-red-docker
docker run --name db --network mi-red-docker -d mongo
docker run --name app --network mi-red-docker -d alpine sleep 3600
```


Cuando instalas Docker, automáticamente crea estas 3 redes:

NAME	DRIVER	Para qué sirve
bridge	bridge	La red por defecto donde se conectan los contenedores cuando no especificas ninguna red.
host	host	Contenedor comparte la red del host (sin NAT).
none	null	Contenedor sin red (aislado totalmente).


```bash
docker network ls

```


# Ejercicio

```bash
docker network create mi-red-docker
docker run --name db --network mi-red-docker -d mongo

docker run --name app --network mi-red-docker -d alpine sleep 3600

docker exec -it app sh
ping db


```

```bash
docker inspect mi-red-docker
docker network inspect mi-red-docker | jq
```



# Que son los drivers de red?

Los drivers de red son los que definen la forma en que se conectan los contenedores entre sí.
Por defecto, Docker usa el driver bridge.
en mi-red-docker, el driver es bridge. porque es la red por defecto. 



# ¿Por qué el default es bridge?

Porque:

- permite que los contenedores se comuniquen entre sí
- tiene aislamiento de red
- soporta DNS interno de Docker
- permite mapear puertos hacia el host
- funciona igual en Linux, Windows y Mac



🎯 Resumen final
| Driver           | Cuándo usar                       | Acceso externo      |
| :--------------- | :-------------------------------- | :------------------ |
| bridge (default) | Desarrollo, microservicios normales | ✔ Con -p            |
| host             | Máximo performance                | ✔ Directo, sin puertos |
| macvlan          | Contenedor con IP real en LAN     | ✔ Por IP propia     |
| overlay          | Cluster Swarm o Kubernetes        | ✔ Entre nodos       |
| none             | Seguridad máxima                  | ❌ No               |