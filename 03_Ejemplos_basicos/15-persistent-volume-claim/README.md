# Ejemplo: 15-persistent-volume-claim

Este ejemplo crea un PersistentVolumeClaim (PVC) para solicitar almacenamiento persistente.

## Archivos
- `15-persistent-volume-claim.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
   ```bash
   cd 15-persistent-volume-claim
   ```

2. Aplica el manifiesto:
   ```bash
   kubectl apply -f 15-persistent-volume-claim.yaml
   ```

3. Verifica el resultado:
   ```bash
   kubectl get pvc
   ```

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 15-persistent-volume-claim.yaml
```
