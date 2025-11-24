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
