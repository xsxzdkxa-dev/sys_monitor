import os
import shutil
import socket
import time
import argparse

def get_memory_info():
    mem = {}
    with open("/proc/meminfo", "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("MemTotal:"):
                parts = line.split()
                mem["total_kb"] = int(parts[1])
            elif line.startswith("MemAvailable:"):
                parts = line.split()
                mem["free_kb"] = int(parts[1])
            if "total_kb" in mem and "free_kb" in mem:
                break

    gb = 1024 ** 2
    total_gb = mem["total_kb"] / gb
    free_gb = mem["free_kb"] / gb
    used_gb = total_gb - free_gb
    used_pct = (used_gb / total_gb) * 100


    return{
                "total_gb": round(total_gb, 1),
                "used_gb": round(used_gb, 1),
                "free_gb": round(free_gb, 1),
                "used_pct": round(used_pct, 1),
        }

def get_disk_usage(path: str = "/"):
    total, used, free = shutil.disk_usage(path)
    gb = 1024 ** 3
    if total > 0:
        total_gb = total / gb
        used_gb = used / gb
        free_gb = free / gb
        used_pct = (used_gb / total_gb) * 100
    else:
        total_gb = 0
        used_gb = 0
        free_gb = 0
        used_pct = 0

    return{
        "total_gb": round(total_gb, 1),
        "used_gb": round(used_gb, 1),
        "free_gb": round(free_gb, 1),
        "used_pct": round(used_pct, 1),
    }


def check_host(host: str = "1.1.1.1", port: int = 53, timeout: float = 1.5) -> dict:
    start = time.perf_counter()
    try:
        conn = socket.create_connection((host, port), timeout=timeout)
        conn.close()
        elapsed_ms = (time.perf_counter() - start) * 1000
        return {
            "host": host,
            "port": port,
            "reachable": True,
            "latency_ms": round(elapsed_ms, 1),
        }
    except OSError:
        return {
            "host": host,
            "port": port,
            "reachable": False,
            "latency_ms": None,
        }

if __name__ == "__main__":
    print(get_memory_info())
    print(get_disk_usage("/"))
    print(check_host())