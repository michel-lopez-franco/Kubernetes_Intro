# Ejemplo: 05-namespace

Este ejemplo crea un Namespace para aislar recursos lógicamente.

## Archivos
- `05-namespace.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
   ```bash
   cd 05-namespace
   ```

2. Aplica el manifiesto:
   ```bash
   kubectl apply -f 05-namespace.yaml
   ```

3. Verifica el resultado:
   ```bash
   kubectl get namespaces
   ```

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 05-namespace.yaml
```
