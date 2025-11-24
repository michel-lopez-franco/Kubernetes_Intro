# Ejemplo: 10-pod-configmap-env

Este ejemplo muestra cómo inyectar un ConfigMap como variables de entorno en un Pod.

## Archivos
- `10-pod-configmap-env.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
   ```bash
   cd 10-pod-configmap-env
   ```

2. Aplica el manifiesto:
   ```bash
   kubectl apply -f 09-configmap.yaml
kubectl apply -f 10-pod-configmap-env.yaml
   ```

3. Verifica el resultado:
   ```bash
   kubectl logs pod-con-config
   ```

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 10-pod-configmap-env.yaml
```
