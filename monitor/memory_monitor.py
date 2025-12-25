import psutil
import time

def get_memory_usage():
    memory = psutil.virtual_memory()
    return memory.percent

while True:
    mem = get_memory_usage()
    print(f"Memory Usage: {mem}%")

    if mem > 80:
        print("⚠️ High Memory usage detected")

    time.sleep(2)
