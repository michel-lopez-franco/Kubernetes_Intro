

```bash
docker compose up --build
docker network inspect 01_python_redis_default
```

el contenedor de la imagen de 01_python_redis-app recuerda que se ejecuta pero se termina. 

```bash
docker run -it --network 01_python_redis_default 01_python_redis-app sh
python main.py
```