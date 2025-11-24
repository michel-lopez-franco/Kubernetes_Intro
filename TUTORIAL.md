# Tutorial de Introducción a Kubernetes

Bienvenido a este tutorial básico de Kubernetes. Aquí aprenderás los conceptos fundamentales y los comandos esenciales para interactuar con tu clúster.

## Prerrequisitos
Para seguir este tutorial, necesitarás tener instalado:
- **kubectl**: La herramienta de línea de comandos de Kubernetes.
- Un clúster de Kubernetes (puedes usar **Minikube**, **Kind**, o **Docker Desktop**).

## Comandos Básicos de Kubectl

`kubectl` es la navaja suiza de Kubernetes. Aquí tienes los comandos más utilizados:

### 1. Ver recursos
Listar recursos es lo primero que harás.
```bash
# Listar todos los Pods en el namespace actual
kubectl get pods

# Listar todos los Servicios
kubectl get services

# Listar todos los Deployments
kubectl get deployments

# Listar todo (pods, services, deployments, etc.)
kubectl get all

# Ver más detalles (IP, Nodo, etc.)
kubectl get pods -o wide
```

### 2. Inspeccionar recursos
Para ver detalles profundos de un recurso específico (eventos, configuración, estado).
```bash
# Describir un pod específico
kubectl describe pod <nombre-del-pod>

# Describir un nodo
kubectl describe node <nombre-del-nodo>
```

### 3. Crear y aplicar recursos
La forma recomendada de gestionar recursos es mediante archivos YAML (declarativo).
```bash
# Crear o actualizar recursos definidos en un archivo YAML
kubectl apply -f archivo.yaml

# Crear o actualizar todos los archivos de una carpeta
kubectl apply -f ./carpeta/
```

### 4. Eliminar recursos
```bash
# Eliminar un recurso definido en un archivo YAML
kubectl delete -f archivo.yaml

# Eliminar un pod por nombre
kubectl delete pod <nombre-del-pod>
```

### 5. Logs y Depuración
```bash
# Ver los logs de un pod
kubectl logs <nombre-del-pod>

# Ver logs en tiempo real (follow)
kubectl logs -f <nombre-del-pod>

# Ejecutar un comando dentro de un contenedor en un pod (como SSH)
kubectl exec -it <nombre-del-pod> -- /bin/bash
# O si la imagen es muy básica (alpine):
kubectl exec -it <nombre-del-pod> -- /bin/sh
```

## Estructura de los Ejemplos
En la carpeta `ejemplos_basicos` encontrarás 20 archivos YAML numerados progresivamente. Cada uno introduce un concepto nuevo.

Para probar un ejemplo, simplemente ejecuta:
```bash
kubectl apply -f ejemplos_basicos/01-pod-simple.yaml
```
