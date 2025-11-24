# Ejemplo: 07-service-nodeport

Este ejemplo crea un Service tipo NodePort para exponer la aplicación en un puerto del nodo.

## Archivos
- `07-service-nodeport.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
   ```bash
   cd 07-service-nodeport
   ```

2. Aplica el manifiesto:
   ```bash
   kubectl apply -f 07-service-nodeport.yaml
   ```

3. Verifica el resultado:
   ```bash
   kubectl get services
   ```

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 07-service-nodeport.yaml
```
