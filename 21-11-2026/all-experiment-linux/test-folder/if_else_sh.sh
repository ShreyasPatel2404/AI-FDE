DISK_USAGE=92

if [ "$DISK_USAGE" -ge 95 ]; then

    echo "CRITICAL: Disk usage is very high"

elif [ "$DISK_USAGE" -ge 80 ]; then

    echo "WARNING: Disk usage is high"

else

    echo "Disk usage is healthy"

fi
