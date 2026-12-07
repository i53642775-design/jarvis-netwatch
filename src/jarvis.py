#!/usr/bin/env python3
import socket
import time
from datetime import datetime

LOG_FILE = "/tmp/jarvis_alerts.log"
CHECK_HOST = "1.1.1.1"
CHECK_PORT = 53
INTERVAL = 5

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect((CHECK_HOST, CHECK_PORT))
        return s.getsockname()[0]
    except OSError:
        return None
    finally:
        s.close()

def log_alert(message):
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{stamp}] J.A.R.V.I.S ALERT: {message}"
    print(line)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")

def main():
    print("J.A.R.V.I.S online and monitoring network... Press Ctrl+C to stop.")
    last_ip = get_local_ip()
    last_online = last_ip is not None
    print(f"J.A.R.V.I.S status -> online={last_online}, ip={last_ip}")

    while True:
        time.sleep(INTERVAL)
        current_ip = get_local_ip()
        current_online = current_ip is not None

        if last_online and not current_online:
            log_alert("Sir, network connection drop ho gaya hai!")
        elif not last_online and current_online:
            log_alert(f"Sir, network wapas aa gaya hai. Naya IP: {current_ip}")
        elif current_online and last_ip != current_ip:
            log_alert(f"Sir, IP address badal gaya hai: {last_ip} se {current_ip}")

        last_online = current_online
        last_ip = current_ip

if __name__ == "__main__":
    main()
