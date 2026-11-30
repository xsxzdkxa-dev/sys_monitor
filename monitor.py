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

if __name__ == "__main__":
    print(get_memory_info())
