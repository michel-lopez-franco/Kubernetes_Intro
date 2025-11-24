# Ejemplo: 09-configmap

Este ejemplo crea un ConfigMap para almacenar configuración no confidencial.

## Archivos
- `09-configmap.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
```bash
cd 09-configmap
```

2. Aplica el manifiesto:
```bash
kubectl apply -f 09-configmap.yaml
```

3. Verifica el resultado:
```bash
kubectl get configmaps
```

4. Verifica el resultado:
```bash
kubectl describe configmap mi-configuracion
```

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 09-configmap.yaml
```
