import psutil
import platform
from datetime import datetime

def get_system_metrics():

    # CPU Usage
    cpu_usage = psutil.cpu_percent(interval=1)

    # Memory Usage
    memory = psutil.virtual_memory()
    ram_usage = memory.percent
    total_ram = round(memory.total / (1024 ** 3), 2)
    available_ram = round(memory.available / (1024 ** 3), 2)

    # Disk Usage
    disk = psutil.disk_usage('/')
    disk_usage = disk.percent
    total_disk = round(disk.total / (1024 ** 3), 2)
    free_disk = round(disk.free / (1024 ** 3), 2)

    # System Uptime
    boot_time = datetime.fromtimestamp(psutil.boot_time())
    uptime = datetime.now() - boot_time

    metrics = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "hostname": platform.node(),
        "operating_system": platform.system(),
        "cpu_usage": cpu_usage,
        "ram_usage": ram_usage,
        "total_ram_gb": total_ram,
        "available_ram_gb": available_ram,
        "disk_usage": disk_usage,
        "total_disk_gb": total_disk,
        "free_disk_gb": free_disk,
        "uptime": str(uptime).split('.')[0]
    }

    return metrics


if __name__ == "__main__":

    system_data = get_system_metrics()

    print("\n========== SERVER MONITORING REPORT ==========")

    for key, value in system_data.items():
        print(f"{key}: {value}")

    print("==============================================")
