# Ejemplo: 12-pod-secret-env

Este ejemplo muestra cómo inyectar un Secret como variables de entorno en un Pod.

## Archivos
- `12-pod-secret-env.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
```bash
cd 12-pod-secret-env
```

2. Aplica el manifiesto:
```bash
kubectl apply -f 11-secret.yaml
kubectl apply -f 12-pod-secret-env.yaml
```

3. Verifica el resultado:
```bash
kubectl logs pod-con-secretos
```

4. Verifica el resultado:
```bash
kubectl describe pod pod-con-secretos
```

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 12-pod-secret-env.yaml
kubectl delete -f 11-secret.yaml
```
