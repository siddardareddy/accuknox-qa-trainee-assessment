import psutil
import time
from datetime import datetime

# Monitoring thresholds
CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 80
PROCESS_THRESHOLD = 200

# Log file
LOG_FILE = "system_health.log"


def log_message(message):
    """Display and save monitoring messages."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted_message = f"[{timestamp}] {message}"

    print(formatted_message)

    with open(LOG_FILE, "a") as file:
        file.write(formatted_message + "\n")


def check_system_health():
    """Collect system metrics and check their thresholds."""

    # CPU usage
    cpu_usage = psutil.cpu_percent(interval=1)

    # Memory usage
    memory_usage = psutil.virtual_memory().percent

    # Disk usage of root filesystem
    disk_usage = psutil.disk_usage("/").percent

    # Number of running processes
    process_count = len(psutil.pids())

    print("\n========== SYSTEM HEALTH REPORT ==========")

    print(f"CPU Usage: {cpu_usage}%")
    print(f"Memory Usage: {memory_usage}%")
    print(f"Disk Usage: {disk_usage}%")
    print(f"Running Processes: {process_count}")

    print("==========================================")

    # Check thresholds
    if cpu_usage > CPU_THRESHOLD:
        log_message(f"ALERT: High CPU usage: {cpu_usage}%")

    if memory_usage > MEMORY_THRESHOLD:
        log_message(f"ALERT: High memory usage: {memory_usage}%")

    if disk_usage > DISK_THRESHOLD:
        log_message(f"ALERT: High disk usage: {disk_usage}%")

    if process_count > PROCESS_THRESHOLD:
        log_message(f"ALERT: High process count: {process_count}")

    if (
        cpu_usage <= CPU_THRESHOLD
        and memory_usage <= MEMORY_THRESHOLD
        and disk_usage <= DISK_THRESHOLD
        and process_count <= PROCESS_THRESHOLD
    ):
        log_message("System health: NORMAL")


if __name__ == "__main__":
    try:
        log_message("System monitoring started.")

        while True:
            check_system_health()
            time.sleep(10)

    except KeyboardInterrupt:
        log_message("System monitoring stopped by user.")
