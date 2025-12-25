import psutil

SAFE_PROCESSES = [
    "System", "Registry", "smss.exe", "csrss.exe",
    "wininit.exe", "services.exe", "lsass.exe"
]

def get_top_memory_process():
    processes = []

    for proc in psutil.process_iter(['pid', 'name', 'memory_percent']):
        try:
            if proc.info['name'] and proc.info['name'] not in SAFE_PROCESSES:
                processes.append(proc)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    processes.sort(
        key=lambda p: p.info['memory_percent'] or 0,
        reverse=True
    )

    if processes:
        return processes[0]
    return None
