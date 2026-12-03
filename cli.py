import argparse
import time

from monitor import check_host, get_cpu_usage, get_disk_usage, get_memory_info

parser = argparse.ArgumentParser(description="Локальний монітор системи та мережі")
parser.add_argument(
    "--watch",
    action="store_true",
    help="Оновлювати звіт у реальному часі до натискання Ctrl+C",
)
parser.add_argument(
    "--interval",
    type=float,
    default=2.0,
    help="Інтервал оновлення в секундах для режиму --watch (за замовчуванням 2.0)",
)

def render_report():
    cpu = get_cpu_usage()
    disk = get_disk_usage("/")
    net = check_host()
    memory = get_memory_info()
    print("\033[2J\033[H", end="")
    print("=== SYS MONITOR ===")
    print(f"CPU:  {cpu['used_pct']}%")
    print(f"RAM:  {memory['used_gb']} / {memory['total_gb']} GB ({memory['used_pct']}%)")
    print(f"Disk: {disk['used_gb']} / {disk['total_gb']} GB ({disk['used_pct']}%)")
    net_status = "OK" if net["reachable"] else "FAIL"
    latency = f"{net['latency_ms']} ms" if net["latency_ms"] is not None else "n/a"
    print(f"Net:  {net['host']}:{net['port']} -> {net_status} ({latency})")

args = parser.parse_args()
try:
    while True:
        render_report()
        if not args.watch:
            break
        time.sleep(args.interval)
except KeyboardInterrupt:
    print("\nМоніторинг зупинено.")