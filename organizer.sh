#!/usr/bin/env bash

ORIGINAL_FILE="grades.csv"
LOG_FILE="organizer.log"
ARCHIVE_DIR="archive"

if [ ! -f "$ORIGINAL_FILE" ]; then
    echo "Error: '$ORIGINAL_FILE' does not exist in the current directory."
    exit 1
fi

if [ ! -d "$ARCHIVE_DIR" ]; then
    mkdir -p "$ARCHIVE_DIR"
    echo "Created directory: $ARCHIVE_DIR"
fi

TIMESTAMP=$(date +"%Y%m%d-%H%M%S")
ARCHIVED_FILENAME="grades_${TIMESTAMP}.csv"

mv "$ORIGINAL_FILE" "${ARCHIVE_DIR}/${ARCHIVED_FILENAME}"

touch "$ORIGINAL_FILE"

LOG_ENTRY="[${TIMESTAMP}] Archived '${ORIGINAL_FILE}' as '${ARCHIVE_DIR}/${ARCHIVED_FILENAME}'"
echo "$LOG_ENTRY" >> "$LOG_FILE"

echo "Archival operation completed successfully!"
echo "Archived file : ${ARCHIVE_DIR}/${ARCHIVED_FILENAME}"
echo "Logged to     : ${LOG_FILE}"
