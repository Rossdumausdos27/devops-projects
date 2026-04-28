#!/bin/bash

echo "================================"
echo "       SYSTEM INFORMATION"
echo "================================"
echo ""
echo "Hostname:     $(hostname)"
echo "Date/Time:    $(date)"
echo "Uptime:       $(uptime -p)"
echo ""
echo "--- CPU ---"
echo "CPU Model:    $(lscpu | grep 'Model name' | cut -d: -f2 | xargs)"
echo "CPU Cores:    $(nproc)"
echo ""
echo "--- MEMORY ---"
free -h
echo ""
echo "--- DISK USAGE ---"
df -h /
echo ""
echo "--- NETWORK ---"
ip -4 addr show | grep inet
echo ""
echo "--- LISTENING PORTS ---"
ss -tulnp
echo ""
echo "================================"
echo "         END OF REPORT"
echo "================================"
