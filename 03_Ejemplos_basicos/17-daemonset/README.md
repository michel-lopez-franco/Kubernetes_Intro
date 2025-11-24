# Ejemplo: 17-daemonset

Este ejemplo crea un DaemonSet para asegurar que corra una copia del Pod en cada nodo.

## Archivos
- `17-daemonset.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
   ```bash
   cd 17-daemonset
   ```

2. Aplica el manifiesto:
   ```bash
   kubectl apply -f 17-daemonset.yaml
   ```

3. Verifica el resultado:
   ```bash
   kubectl get daemonsets
kubectl get pods -o wide
   ```

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 17-daemonset.yaml
```
