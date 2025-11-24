# Construir una Imagen (Build)

## Descripción
Convertir el Dockerfile en una imagen utilizable. `-t` le da un nombre (tag).

## Cómo construir
```bash
docker build -t mi-primera-imagen .
```

## Añadir un tag
```bash
docker tag mi-primera-imagen:latest mi-primera-imagen:1.0.0 
```

La nueva imagen se puede usar como `mi-primera-imagen:1.0.0`, y es la misma imagen que `mi-primera-imagen:latest`.  



# Ejercicio 

```bash
docker build -t mi-primera-imagen .
docker run -it --name mi-primera-imagen mi-primera-imagen sh
touch /info2.txt
echo "Esta es mi imagen construida" > /info2.txt

docker commit mi-primera-imagen mi-primera-imagen:1.0.0

docker run -it mi-primera-imagen:1.0.0 sh   
cat /info2.txt
```



