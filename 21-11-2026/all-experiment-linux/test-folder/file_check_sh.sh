LOG_FILE="logs/application.log"

if [ -f "$LOG_FILE" ]; then
    echo "Log file exists"
else
    echo "Log file does not exist"
fi
