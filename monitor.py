import psutil, time, datetime
from colorama import Fore, Style, init
init(autoreset=True)

LOG_FILE = "health_log.txt"
CPU_WARN = 80
RAM_WARN = 80
DISK_WARN = 90

def log(msg):
    with open(LOG_FILE, "a") as f:
        f.write(msg + "\n")

def check():
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cpu  = psutil.cpu_percent(interval=1)
    ram  = psutil.virtual_memory().percent
    disk = psutil.disk_usage('C:\\').percent

    net = psutil.net_io_counters()
    sent = round(net.bytes_sent / (1024 * 1024), 2)
    recv = round(net.bytes_recv / (1024 * 1024), 2)

    cpu_col  = Fore.RED if cpu  >= CPU_WARN  else Fore.GREEN
    ram_col  = Fore.RED if ram  >= RAM_WARN  else Fore.GREEN
    disk_col = Fore.RED if disk >= DISK_WARN else Fore.GREEN

    now_line = f"[{now}] CPU:{cpu}% RAM:{ram}% DISK:{disk}% SENT:{sent}MB RECV:{recv}MB"

    print("=" * 60)
    print(f"[{now}]  CPU: {cpu_col}{cpu}%{Style.RESET_ALL}  "
          f"RAM: {ram_col}{ram}%{Style.RESET_ALL}  "
          f"DISK: {disk_col}{disk}%{Style.RESET_ALL}")
    print(f"NET: ↑{sent}MB ↓{recv}MB")

    if cpu >= CPU_WARN:
        print(Fore.RED + f"  ⚠ ALERT: CPU usage high ({cpu}%)")
    if ram >= RAM_WARN:
        print(Fore.RED + f"  ⚠ ALERT: RAM usage high ({ram}%)")
    if disk >= DISK_WARN:
        print(Fore.RED + f"  ⚠ ALERT: Disk usage high ({disk}%)")

    log(now_line)

print("=" * 60)
print(" SYSTEM HEALTH MONITOR ")
print(" Press Ctrl+C to stop")
print("=" * 60)

while True:
    check()
    time.sleep(5)