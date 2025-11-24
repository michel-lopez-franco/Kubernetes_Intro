# Ejemplo: 04-deployment-replicas

Este ejemplo crea un Deployment con 3 réplicas para alta disponibilidad.

## Archivos
- `04-deployment-replicas.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
   ```bash
   cd 04-deployment-replicas
   ```

2. Aplica el manifiesto:
   ```bash
   kubectl apply -f 04-deployment-replicas.yaml
   ```

3. Verifica el resultado:
   ```bash
   kubectl get deployments
kubectl get pods
   ```

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 04-deployment-replicas.yaml
```
