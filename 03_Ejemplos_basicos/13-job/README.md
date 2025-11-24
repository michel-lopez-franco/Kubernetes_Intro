# Ejemplo: 13-job

Este ejemplo crea un Job que ejecuta una tarea finita (cálculo de Pi) y termina.

## Archivos
- `13-job.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
```bash
cd 13-job
```

2. Aplica el manifiesto:
```bash
kubectl apply -f 13-job.yaml
```

3. Verifica el resultado:
```bash
kubectl get jobs
kubectl get pods
```

4. Verifica el resultado:
```bash
kubectl describe job mi-job-batch
```


5. Verifica el resultado:
```bash
kubectl logs mi-job-batch-cg7tp
```

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 13-job.yaml
```
