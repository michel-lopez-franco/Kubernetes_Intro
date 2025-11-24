# Ejemplo: 16-pod-pvc

Este ejemplo crea un Pod que monta el volumen persistente solicitado por el PVC.

## Archivos
- `16-pod-pvc.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
   ```bash
   cd 16-pod-pvc
   ```

2. Aplica el manifiesto:
   ```bash
   kubectl apply -f 15-persistent-volume-claim.yaml
kubectl apply -f 16-pod-pvc.yaml
   ```

3. Verifica el resultado:
   ```bash
   kubectl get pods
   ```

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 16-pod-pvc.yaml
```
