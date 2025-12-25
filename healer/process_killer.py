import psutil

def terminate_process(process):
    try:
        process.terminate()
        return True
    except Exception:
        return False
