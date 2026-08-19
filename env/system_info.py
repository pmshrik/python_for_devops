#system info check
import psutil
def system_details():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent

    system_info = {
        "cpu": cpu,
        "memory": memory,
        "disk": disk
    }

    return system_info
print(system_details())
