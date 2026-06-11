import os
import shutil

# CPU and memory
def check_memory():
    with open('/proc/meminfo') as f:
        lines = f.readlines()

    total = int(lines[0].split()[1])
    available = int(lines[2].split()[1])
    used = total - available
    percent = (used / total) * 100

    print(f"Memory Total:    {total // 1024} MB")
    print(f"Memory Used:     {used // 1024} MB")
    print(f"Memory Available:{available // 1024} MB")
    print(f"Memory Usage:    {percent:.1f}%")

    if percent > 80:
        print("⚠️  WARNING: Memory usage is high!")
    else:
         print("✅ Memory usage is healthy")

# Disk Usage
def check_disk():
    total, used, free = shutil.disk_usage("/")
    percent = (used / total) * 100


    print(f"Disk Total:    {total // (2**30)} GB")
    print(f"Disk Used:     {used //  (2**30)} GB")
    print(f"Disk Free:     {free //  (2**30)} GB")
    print(f"Disk Usage:    {percent:.1f}%")

    if percent > 80:
         print("⚠️ WARNING: Disk usage is high!")
    else:
        print("✅ Memory usage is healthy")

# Main
def main():
     print("==============================")
     print("     PYTHON HEALTH CHECKER")
     print("==============================")
     print("")
     print("--- MEMORY ---")
     check_memory()
     print("")
     print("--- DISK ---")
     check_disk()
     print("")
     print("==============================")

main()
