import psutil
import time

def get_disk_usage():
    disk = psutil.disk_usage('/')
    return disk.percent

while True:
    usage = get_disk_usage()
    print(f"Disk Usage: {usage}%")

    if usage > 85:
        print("⚠️ Disk space running low")

    time.sleep(5)
