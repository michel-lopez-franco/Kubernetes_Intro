# Ejemplo: 01-pod-simple

Este ejemplo crea un Pod básico ejecutando un servidor web Nginx.

## Archivos
- `01-pod-simple.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
```bash
cd 01-pod-simple
```

2. Aplica el manifiesto:

```bash
kubectl apply -f 01-pod-simple.yaml
```

3. Verifica el resultado:
```bash
kubectl get pods
```


4. Entrar al pod:
```bash
kubectl exec -it mi-primer-pod -- sh
```

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 01-pod-simple.yaml
```
