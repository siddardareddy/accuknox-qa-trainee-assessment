import requests
import time
from datetime import datetime

# Application URL to monitor
URL =  "https://www.google.com"

# Maximum time to wait for a response
TIMEOUT = 5

# HTTP status codes considered successful
SUCCESS_CODES = [200]

# Log file
LOG_FILE = "application_health.log"


def log_message(message):
    """Display and save health-check results."""

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted_message = f"[{timestamp}] {message}"

    print(formatted_message)

    with open(LOG_FILE, "a") as file:
        file.write(formatted_message + "\n")


def check_application():

    try:
        start_time = time.perf_counter()

        response = requests.get(URL, timeout=TIMEOUT)

        end_time = time.perf_counter()

        response_time = (end_time - start_time) * 1000

        status_code = response.status_code

        if status_code in SUCCESS_CODES:
            log_message(
                f"UP | HTTP Status: {status_code} | "
                f"Response Time: {response_time:.2f} ms"
            )

        else:
            log_message(
                f"DOWN | HTTP Status: {status_code} | "
                f"Response Time: {response_time:.2f} ms"
            )

    except requests.exceptions.Timeout:
        log_message("DOWN | Application request timed out.")

    except requests.exceptions.ConnectionError:
        log_message("DOWN | Unable to connect to the application.")

    except requests.exceptions.RequestException as error:
        log_message(f"DOWN | Request failed: {error}")


if __name__ == "__main__":
    try:
        log_message("Application monitoring started.")

        while True:
            check_application()
            time.sleep(10)

    except KeyboardInterrupt:
        log_message("Application monitoring stopped by user.")
