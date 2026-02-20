import subprocess
import time
import socket
import sys
import os
from scapy.all import ARP, Ether, srp, conf
# -------------------------
# WIFI CHECK
# -------------------------
connected_ssid = None
result = subprocess.run(
    "nmcli -t -f active,ssid dev wifi",
    shell=True,
    capture_output=True,
    text=True
)
for line in result.stdout.splitlines():
    if line.startswith("yes:"):
        connected_ssid = line.split(":")[1]
if not connected_ssid:
    print("Not connected to WiFi.")
    sys.exit()
# -------------------------
# GET LOCAL IP
# -------------------------
ip_result = subprocess.run(
    "hostname -I",
    shell=True,
    capture_output=True,
    text=True
)
local_ip = None
for ip in ip_result.stdout.strip().split():
    if ip.startswith(("192.168.", "10.", "172.")):
        local_ip = ip
        break
if not local_ip:
    print("No LAN IP found.")
    sys.exit()
ip_parts = local_ip.split(".")
network_range = f"{ip_parts[0]}.{ip_parts[1]}.{ip_parts[2]}.0/24"
# Auto detect interface (no hardcoding)
iface = conf.iface
print("Using interface:", iface)
print("Network range:", network_range)
time.sleep(2)
# -------------------------
# ARP SCAN
# -------------------------
def arp_scan(network):
    # Wake devices (ping sweep)
    for i in range(1, 255):
        subprocess.Popen(
            f"ping -c 1 -W 1 {ip_parts[0]}.{ip_parts[1]}.{ip_parts[2]}.{i} > /dev/null 2>&1",
            shell=True
        )
    arp = ARP(pdst=network)
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")
    packet = ether / arp
    result = srp(packet, timeout=2, iface=iface, verbose=0)[0]
    devices = {}
    for sent, received in result:
        ip = received.psrc
        mac = received.hwsrc
        try:
            hostname = socket.gethostbyaddr(ip)[0]
        except:
            hostname = "Unknown"

        devices[(ip, mac)] = hostname

    return devices
# -------------------------
# DASHBOARD LOOP
# -------------------------
previous_devices = {}
missing_counter = {}
events = []
DISCONNECT_THRESHOLD = 3
while True:
    current_devices = arp_scan(network_range)
    # Detect joins
    for device in current_devices:
        if device not in previous_devices:
            events.append(f"+ Device joined: {current_devices[device]} ({device[0]})")
    # Detect disconnects
    for device in previous_devices:
        if device not in current_devices:
            missing_counter[device] = missing_counter.get(device, 0) + 1

            if missing_counter[device] >= DISCONNECT_THRESHOLD:
                events.append(f"- Device disconnected: {previous_devices[device]} ({device[0]})")
                missing_counter.pop(device, None)
        else:
            missing_counter[device] = 0
    # -------------------------
    # DRAW DASHBOARD
    # -------------------------
    os.system("clear")
    print("="*40)
    print("   WIFI NETWORK MONITOR")
    print("="*40)
    print(f"Connected SSID: {connected_ssid}")
    print(f"Interface: {iface}")
    print(f"Local IP: {local_ip}\n")
    print("Active Devices:\n")
    for device in current_devices:
        hostname = current_devices[device]
        print(f"[+] {hostname:<20} {device[0]}")
    print("\nEvents:\n")
    for e in events[-5:]:
        print(e)
    previous_devices = current_devices.copy()
    time.sleep(5)
