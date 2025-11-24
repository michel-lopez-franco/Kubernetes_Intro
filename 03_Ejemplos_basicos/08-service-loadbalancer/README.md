# Ejemplo: 08-service-loadbalancer

Este ejemplo crea un Service tipo LoadBalancer para exposición externa (típico en nubes).

## Archivos
- `08-service-loadbalancer.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
```bash
cd 08-service-loadbalancer
```

2. Aplica el manifiesto:
```bash
kubectl apply -f 08-service-loadbalancer.yaml
```

3. Verifica el resultado:
```bash
kubectl get services
```

4. Verifica el resultado:
```bash
kubectl describe service mi-servicio-lb
``` 

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 08-service-loadbalancer.yaml
```
