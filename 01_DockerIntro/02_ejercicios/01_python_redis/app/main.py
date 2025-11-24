import redis
import os

host = os.getenv("REDIS_HOST", "redis")
port = int(os.getenv("REDIS_PORT", 6379))

r = redis.Redis(host=host, port=port, db=0)

r.set('foo', 'bar')
print(r.get('foo'))

if r.exists('contador') == 0:
    r.set('contador', 0)

for i in range(10):
    contador = int(r.get('contador'))
    r.set('contador', contador + 1)
    print(contador)
