# Ejemplo: 11-secret

Este ejemplo crea un Secret para almacenar datos sensibles codificados en base64.

## Archivos
- `11-secret.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
```bash
cd 11-secret
```

2. Aplica el manifiesto:
```bash
kubectl apply -f 11-secret.yaml
```

3. Verifica el resultado:
```bash
kubectl get secrets
```

4. Verifica el resultado:
```bash
kubectl describe secret mis-secretos
```


## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 11-secret.yaml
```
