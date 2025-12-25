import psutil
import os
import time
from datetime import datetime

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def get_stats():
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent
    return cpu, mem, disk

def status(cpu, mem, disk):
    if cpu > 80 or mem > 85 or disk > 90:
        return "⚠️ WARNING"
    return "✅ STABLE"

while True:
    clear()
    cpu, mem, disk = get_stats()
    sys_status = status(cpu, mem, disk)

    print("=" * 45)
    print("🧠 SELF-HEALING OS — LIVE DASHBOARD")
    print("=" * 45)
    print(f"🕒 Time      : {datetime.now().strftime('%H:%M:%S')}")
    print(f"⚙️ CPU Usage : {cpu}%")
    print(f"🧠 Memory   : {mem}%")
    print(f"💾 Disk     : {disk}%")
    print("-" * 45)
    print(f"📊 STATUS   : {sys_status}")
    print("=" * 45)

    time.sleep(3)
