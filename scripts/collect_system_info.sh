#!/bin/bash

echo "===== SYSTEM INFORMATION ====="

echo ""
echo "Operating System:"
uname -s

echo ""
echo "Kernel Version:"
uname -r

echo ""
echo "Architecture:"
uname -m

echo ""
echo "CPU Information:"
sysctl -n machdep.cpu.brand_string 2>/dev/null || lscpu 2>/dev/null

echo ""
echo "Memory Information:"
sysctl hw.memsize 2>/dev/null || free -h 2>/dev/null

echo ""
echo "Storage Information:"
df -h /

echo ""
echo "===== COLLECTION COMPLETE ====="
