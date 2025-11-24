# Ejemplo: 02-pod-multi-container

Este ejemplo muestra cómo ejecutar múltiples contenedores en un mismo Pod (patrón Sidecar).

## Archivos
- `02-pod-multi-container.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
   ```bash
   cd 02-pod-multi-container
   ```

2. Aplica el manifiesto:
   ```bash
   kubectl apply -f 02-pod-multi-container.yaml
   ```

3. Verifica el resultado:
   ```bash
   kubectl get pods
kubectl logs pod-multi-contenedor -c sidecar-shell
   ```

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 02-pod-multi-container.yaml
```
