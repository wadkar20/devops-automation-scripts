#!/bin/bash
# AWS S3 Backup Script
# Backs up important files to S3 bucket

DATE=$(date +%Y%m%d)
BACKUP_DIR="/var/backups"
S3_BUCKET="s3://my-backup-bucket"
SOURCE_DIR="/var/www/html"

# Create backup directory if not exists
mkdir -p $BACKUP_DIR

# Create compressed backup
tar -czf $BACKUP_DIR/backup_$DATE.tar.gz $SOURCE_DIR

# Upload to S3
aws s3 cp $BACKUP_DIR/backup_$DATE.tar.gz $S3_BUCKET/

# Remove local backup older than 7 days
find $BACKUP_DIR -name "backup_*.tar.gz" -mtime +7 -delete

echo "Backup completed: backup_$DATE.tar.gz"
