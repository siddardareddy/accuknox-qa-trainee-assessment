

This repository contains my solutions for Problem Statement 2 of the AccuKnox QA Trainee Practical Assessment, implemented using Python on Ubuntu Linux.

## Objective 1: System Health Monitoring Script

**File:** `system_health_monitor.py`

### Description
A Python script that monitors the health of a Linux system by collecting CPU usage, memory usage, disk usage, and running process count.

### Features
- Monitors CPU utilization.
- Checks RAM utilization.
- Monitors root filesystem disk usage.
- Counts running processes.
- Generates alerts when predefined thresholds are exceeded.
- Displays timestamped messages in the terminal.
- Stores monitoring results in a log file.
- Supports continuous monitoring at 10-second intervals.
- Stops gracefully using Ctrl+C.

### Thresholds
Metric | Threshold |
|---|---:|
| CPU usage | 80% |
| Memory usage | 80% |
| Disk usage | 80% |
| Running processes | 200 |

### Installation
```bash
sudo apt update
sudo apt install python3-psutil
```

### Execution
```bash
python3 system_health_monitor.py
```

### Testing
- Verified normal system health reporting.
- Temporarily lowered the CPU threshold to verify alert generation.
- Verified that alerts were saved in `system_health.log`.
- Tested continuous monitoring and graceful shutdown.

---

## Objective 2: Application Health Checker

**File:** `application_health_checker.py`

### Description
A Python script that checks application availability by sending HTTP GET requests and evaluating the returned HTTP status codes.

### Features
- Sends HTTP requests to a configured application URL.
- Checks HTTP response status codes.
- Reports application status as UP or DOWN.
- Measures application response time.
- Detects connection failures and request timeouts.
- Records timestamped results in a log file.
- Supports continuous monitoring at 10-second intervals.
- Stops gracefully using Ctrl+C.

### Configuration
| Parameter | Value |
|---|---|
| Default URL | https://www.google.com |
| Request timeout | 5 seconds |
| Successful HTTP status | 200 |
| Monitoring interval | 10 seconds |

### Installation
```bash
sudo apt update
sudo apt install python3-requests
```

### Execution
```bash
python3 application_health_checker.py
```

### Testing
- Verified successful HTTP 200 response.
- Tested HTTP 404 error response.
- Tested connection failure using an unavailable localhost port.
- Verified response-time measurement.
- Tested continuous monitoring and graceful shutdown.

---

## Technologies Used
- Python 3.12
- Ubuntu Linux
- psutil
- Requests
- HTTP

## Project Structure

```text
accuknox-assessment/
├── system_health_monitor.py
├── system_health.log
├── application_health_checker.py
├── application_health.log
└── README.md
```


