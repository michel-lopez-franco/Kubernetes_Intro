# Ejemplo: 14-cronjob

Este ejemplo crea un CronJob que ejecuta una tarea programada periódicamente.

## Archivos
- `14-cronjob.yaml`: Definición del recurso Kubernetes.

## Cómo ejecutar

1. Asegúrate de estar en la carpeta del ejemplo:
   ```bash
   cd 14-cronjob
   ```

2. Aplica el manifiesto:
   ```bash
   kubectl apply -f 14-cronjob.yaml
   ```

3. Verifica el resultado:
   ```bash
   kubectl get cronjobs
kubectl get jobs --watch
   ```

## Limpieza

Para borrar los recursos creados:
```bash
kubectl delete -f 14-cronjob.yaml
```
