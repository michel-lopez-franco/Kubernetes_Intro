# Ejemplo: 20-resource-limits

Este ejemplo crea un Pod con límites y solicitudes de recursos (CPU y Memoria) definidos.

## Archivos
- `20-resource-limits.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
   ```bash
   cd 20-resource-limits
   ```

2. Aplica el manifiesto:
   ```bash
   kubectl apply -f 20-resource-limits.yaml
   ```

3. Verifica el resultado:
   ```bash
   kubectl describe pod pod-con-limites
   ```

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 20-resource-limits.yaml
```
