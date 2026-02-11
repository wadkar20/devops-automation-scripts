#!/usr/bin/env python3
"""
System Monitoring Script
Checks CPU, Memory, and Disk usage and sends alerts
"""

import psutil
import smtplib
from email.mime.text import MIMEText

# Thresholds
CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 90

def check_cpu():
    cpu_percent = psutil.cpu_percent(interval=1)
    if cpu_percent > CPU_THRESHOLD:
        return f"High CPU Usage: {cpu_percent}%"
    return None

def check_memory():
    memory = psutil.virtual_memory()
    if memory.percent > MEMORY_THRESHOLD:
        return f"High Memory Usage: {memory.percent}%"
    return None

def check_disk():
    disk = psutil.disk_usage('/')
    if disk.percent > DISK_THRESHOLD:
        return f"High Disk Usage: {disk.percent}%"
    return None

def send_alert(message):
    print(f"ALERT: {message}")
    # Add email sending logic here if needed

if __name__ == "__main__":
    alerts = []
    
    cpu_alert = check_cpu()
    if cpu_alert:
        alerts.append(cpu_alert)
    
    memory_alert = check_memory()
    if memory_alert:
        alerts.append(memory_alert)
    
    disk_alert = check_disk()
    if disk_alert:
        alerts.append(disk_alert)
    
    if alerts:
        for alert in alerts:
            send_alert(alert)
    else:
        print("All systems normal")
