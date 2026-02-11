# DevOps Automation Scripts

Collection of useful automation scripts for DevOps operations.

## Scripts

### 1. backup-script.sh
Automated backup script that:
- Creates compressed backups of specified directories
- Uploads to AWS S3
- Manages backup retention (7 days)
- Can be scheduled via cron

**Usage:**
```bash
chmod +x backup-script.sh
./backup-script.sh
```

### 2. monitor-system.py
System monitoring script that:
- Checks CPU, Memory, and Disk usage
- Sends alerts when thresholds exceeded
- Can be integrated with email/Slack notifications

**Usage:**
```bash
python3 monitor-system.py
```

## Requirements
- AWS CLI (for backup script)
- Python 3.x with psutil (for monitoring script)

## Installation
```bash
pip install psutil
```

## Author
Sakshi Wadkar - DevOps Engineer


