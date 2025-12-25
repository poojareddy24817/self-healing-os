import psutil
import time

def get_cpu_usage():
    return psutil.cpu_percent(interval=1)

while True:
    cpu = get_cpu_usage()
    print(f"CPU Usage: {cpu}%")

    if cpu > 80:
        print("⚠️ High CPU usage detected")

    time.sleep(2)
