# Ejemplo: 19-ingress

Este ejemplo crea un recurso Ingress para gestionar el acceso externo HTTP/HTTPS.

## Archivos
- `19-ingress.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
```bash
cd 19-ingress
```

2. Aplica el manifiesto:
```bash
kubectl apply -f 19-ingress.yaml
```

3. Verifica el resultado:
```bash
kubectl get ingress
```

4. Verifica el resultado:
```bash
kubectl describe ingress mi-ingress
```

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 19-ingress.yaml
```
