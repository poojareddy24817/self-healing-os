import psutil
import time
from datetime import datetime
from healer.memory_healer import get_top_memory_process
from healer.process_killer import terminate_process


LOG_FILE = "logs/system_log.txt"

# 🔐 SAFETY FLAG
AUTO_HEAL_ENABLED = False   # change to True only if you want auto-kill

def log(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as file:
        file.write(f"[{timestamp}] {message}\n")

def get_cpu():
    return psutil.cpu_percent(interval=1)

def get_memory():
    return psutil.virtual_memory().percent

def get_disk():
    return psutil.disk_usage('/').percent

while True:
    cpu = get_cpu()
    memory = get_memory()
    disk = get_disk()

    print(f"CPU: {cpu}% | Memory: {memory}% | Disk: {disk}%")

    if memory > 85:
        process = get_top_memory_process()
        print("STATUS: HEALING")

        if process:
            pname = process.info['name']
            pmem = process.info['memory_percent']

            msg = f"High memory ({memory}%). Candidate: {pname} ({pmem:.2f}%)"
            print("⚠️", msg)
            log(msg)

            if AUTO_HEAL_ENABLED:
                if terminate_process(process):
                    log(f"❌ Terminated {pname} safely")
                    print(f"❌ Terminated {pname}")
                else:
                    log(f"⚠️ Failed to terminate {pname}")
        else:
            log("High memory but no safe process found")

    else:
        print("STATUS: STABLE")
        log("System stable")

    time.sleep(5)
