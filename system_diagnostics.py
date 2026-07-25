import psutil

print("--- System Health Report ---")
print("------ CPU Usage ---------")
print(f"{psutil.cpu_percent(interval=1)}%")

print("--------- RAM --------")
mem = psutil.virtual_memory()
print(f"{mem.used / (1024**3):.2f} GiB / {mem.total / (1024**3):.2f} GiB available")

print("-------- Disk Usage -----------")
for partition in psutil.disk_partitions(all=False):
    # Filter out container-specific or virtual system paths if needed
    if "resolv.conf" in partition.mountpoint or "hostname" in partition.mountpoint or "hosts" in partition.mountpoint:
        continue
        
    try:
        usage = psutil.disk_usage(partition.mountpoint)
        # Clean up the display path if you mounted the host root
        display_path = partition.mountpoint.replace("/host_root", "") or "/"
        
        print(f"Mount: {display_path:<18} | Total: {usage.total / (1024**3):>7.2f} GiB | Free: {usage.free / (1024**3):>7.2f} GiB | Used: {usage.percent:>5.1f}%")
    except PermissionError:
        continue