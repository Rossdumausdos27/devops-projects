
#!/usr/bin/env python3

import subprocess

servers = [
    "8.8.8.8",
    "8.8.4.4",
    "1.1.1.1",
    "192.168.100.1",
    "192.168.100.999"
]

def ping_server(ip):
    result = subprocess.run(
        ["ping", "-c", "1", "-W", "2", ip],
        capture_output=True,
        text=True
    )
    if result.returncode == 0:
        output = result.stdout
        for line in output.split('\n'):
            if 'time=' in line:
                time = line.split('time=')[1].split(' ')[0]
                return True, f"{time}ms"
        return True, "unknown"
    return False, None

def main():
    print("=============================")
    print("     NETWORK PING CHECKER")
    print("=============================")
    print("")
    reachable = []
    unreachable = []
    for server in servers:
        is_up, response_time = ping_server(server)
        if is_up:
            print(f"✅ {server} is reachable - {response_time}")
            reachable.append(server)
        else:
            print(f"❌ {server} is unreachable")
            unreachable.append(server)
    print("")
    print("=============================")
    print(f"✅ Reachable:   {len(reachable)}")
    print(f"❌ Unreachable: {len(unreachable)}")
    print("=============================")

main()
