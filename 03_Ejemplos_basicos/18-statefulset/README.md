# Ejemplo: 18-statefulset

Este ejemplo crea un StatefulSet para aplicaciones que requieren identidad de red estable y orden.

## Archivos
- `18-statefulset.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
   ```bash
   cd 18-statefulset
   ```

2. Aplica el manifiesto:
   ```bash
   kubectl apply -f 18-statefulset.yaml
   ```

3. Verifica el resultado:
   ```bash
   kubectl get statefulsets
kubectl get pods
   ```

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 18-statefulset.yaml
```
