import random
import time


print("Simulando pings a google.com")


while True:
    print("-"*50)
    print("Ping a google.com")
    if random.randint(0, 100) <= 20:
        print("Ping fallido")
    else:
        print("Ping exitoso")
    time.sleep(1)


