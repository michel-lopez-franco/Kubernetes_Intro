# Ejemplo: 03-deployment-simple

Este ejemplo crea un Deployment que gestiona un Pod de Nginx, asegurando que esté corriendo.

## Archivos
- `03-deployment-simple.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
```bash
cd 03-deployment-simple
```

2. Aplica el manifiesto:
```bash
kubectl apply -f 03-deployment-simple.yaml
```

3. Verifica el resultado:
```bash
kubectl get deployments
kubectl get pods
```

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 03-deployment-simple.yaml
```




## 🧩 Explicación completa del manifiesto
```bash
apiVersion: apps/v1
```

🔹 La versión de la API de Kubernetes que se usa para este tipo de recurso (Deployment).
Sin esto Kubernetes no sabe cómo interpretar el archivo.

```bash
kind: Deployment
```

🔹 Es el tipo de recurso que vas a crear.
En este caso: un Deployment, que gestiona Pods y ReplicaSets automáticamente.

```bash
metadata:
  name: mi-primer-deployment
```

🔹 metadata contiene información sobre el recurso.
🔸 name: el nombre del Deployment, útil para identificarlo dentro del clúster.

```bash
spec:
```

🔹 Aquí comienzas la especificación del comportamiento del Deployment.

🔥 Dentro de spec:

```bash
  replicas: 3
```

🔹 Indica cuántos Pods idénticos debe mantener activos el Deployment.
En este caso Kubernetes correrá 3 copias de la app.

✔ Si uno se cae → Kubernetes crea otro.
✔ Si aumentas este número → escala horizontalmente.

```bash
  selector:
    matchLabels:
      app: web-app
```

🔹 El selector define qué Pods pertenecen a este Deployment.
Kubernetes busca Pods que tengan la etiqueta:

```bash
app: web-app
```

Si coinciden → los administra.
Si no coinciden → no los toma en cuenta.

```bash
  template:
```

🔹 Es la plantilla del Pod.
Cada vez que Kubernetes crea un Pod, usa esta plantilla.

🧱 Dentro de template:
```bash
    metadata:
      labels:
        app: web-app
```

🔹 Aquí defines las etiquetas que tendrán los Pods creados.
Estas etiquetas deben coincidir con el selector de arriba.

```bash
    spec:
      containers:
      - name: nginx
        image: nginx:alpine
```   

✔ spec del Pod

Define el contenido del Pod.

✔ containers

Lista de contenedores dentro del Pod (puedes tener más de uno si quieres).

✔ Contenedor:

```bash
name: nginx
```

Nombre interno del contenedor.

```bash
image: nginx:alpine
```

La imagen de Docker que se usará.
nginx:alpine = Nginx sobre Alpine Linux (ligera y rápida).

🧠 Resumen rápido (para acordarte siempre)
Sección	Qué hace
apiVersion	Versión de la API usada para interpretar el recurso
kind	Tipo de recurso → Deployment
metadata	Nombre y etiquetas del recurso
spec.replicas	Cuántos Pods mantener
spec.selector	Qué Pods controla el Deployment
template	Cómo serán los Pods que crea
template.metadata.labels	Etiquetas del Pod
template.spec.containers	Qué contenedores corre el Pod
image	Imagen Docker a usar