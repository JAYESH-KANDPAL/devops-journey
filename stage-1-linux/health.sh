#!/usr/bin/env bash
set -euo pipefail

# Threshold percentage for disk usage warning (override with THRESHOLD=1 ./health.sh)
THRESHOLD="${THRESHOLD:-80}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPORT_DIR="${SCRIPT_DIR}/reports"
mkdir -p "${REPORT_DIR}"

TIMESTAMP="$(date '+%Y-%m-%d-%H')"
REPORT_FILE="${REPORT_DIR}/health-${TIMESTAMP}.txt"

DISK_USAGE="$(df / | awk 'NR==2 {gsub("%", "", $5); print $5}')"

{
  echo "=== Server Health Report ==="
  echo "Date: $(date)"
  echo "User: $(whoami)"
  echo ""
  echo "--- Disk Usage ---"
  df -h /
  echo ""
  if [ "${DISK_USAGE}" -gt "${THRESHOLD}" ]; then
    echo "WARNING: Root disk usage is ${DISK_USAGE}% (above ${THRESHOLD}% threshold)"
    echo ""
  fi
  echo "--- Memory ---"
  free -h
  echo ""
  echo "--- Top 5 Processes by Memory ---"
  ps aux --sort=-%mem | head -n 6
} | tee "${REPORT_FILE}"
