# Ejemplo: 06-service-clusterip

Este ejemplo crea un Service tipo ClusterIP para comunicación interna entre Pods.

## Archivos
- `06-service-clusterip.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
   ```bash
   cd 06-service-clusterip
   ```

2. Aplica el manifiesto:
   ```bash
   kubectl apply -f 06-service-clusterip.yaml
   ```

3. Verifica el resultado:
   ```bash
   kubectl get services
   ```

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 06-service-clusterip.yaml
```
