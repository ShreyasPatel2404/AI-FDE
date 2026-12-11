log_message() {

    MESSAGE="$1"
    SECOND_ARG="$2"

    echo "$(date '+%Y-%m-%d %H:%M:%S') : $MESSAGE"

}

log_message "Application started" "20"
log_message "Checking memory"
log_message "Application stopped"


RETRY=1
MAX_RETRIES=3

while [ "$RETRY" -le "$MAX_RETRIES" ]
do
    echo "Attempt: $RETRY"

    RETRY=$((RETRY + 1))

    sleep 2
done





for FILE in ./*.log
do
    if [ -f "$FILE" ]; then
        echo "Inspecting: $FILE"
    fi
done
