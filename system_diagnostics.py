import os
import psutil
from fastapi import FastAPI

# 1. Create the FastAPI instance
app = FastAPI(title="System Health Diagnostics")

# 2. Define the root endpoint for your web browser
@app.get("/")
def get_system_health():
    # --- CPU ---
    cpu_usage = psutil.cpu_percent(interval=1)

    # --- RAM ---
    mem = psutil.virtual_memory()
    ram_info = {
        "used_gib": round(mem.used / (1024**3), 2),
        "total_gib": round(mem.total / (1024**3), 2),
        "percent": mem.percent
    }

    # --- Disk Storage ---
    disks = []
    for partition in psutil.disk_partitions(all=True):
        # Skip virtual container paths
        if any(p in partition.mountpoint for p in ["resolv.conf", "hostname", "hosts", "proc", "sys", "etc"]):
            continue

        try:
            usage = psutil.disk_usage(partition.mountpoint)
            # Format display path for host root
            display_path = partition.mountpoint.replace("/host_root", "") or "/"

            disks.append({
                "mount": display_path,
                "total_gib": round(usage.total / (1024**3), 2),
                "free_gib": round(usage.free / (1024**3), 2),
                "used_percent": usage.percent
            })
        except (PermissionError, FileNotFoundError):
            continue

    return {
        "status": "online",
        "cpu_percent": cpu_usage,
        "ram": ram_info,
        "disks": disks
    }