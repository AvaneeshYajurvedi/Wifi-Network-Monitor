# Wifi-Network-Monitor
A real-time WiFi network monitoring tool built with Python and Scapy that scans your local network, detects connected devices and displays events in a live terminal dashboard.
Designed for learning networking concepts, ARP scanning, and real-time monitoring using Linux tools.

## Features
1. Automatically detects connected WiFi network (SSID).

2. Finds local LAN IP and builds network range automatically.

3. ARP-based device discovery.

4. Live device monitoring.

5. Real-time event log.

## How It Works
The tool performs periodic ARP scans across your local network:

1. Uses nmcli to detect current WiFi connection.

2. Retrieves local IP using hostname -I.

3. Calculates network range (e.g. 192.168.x.0/24).

4. Sends broadcast ARP requests using Scapy.

5. Tracks device presence across scans.

## Requirements

Linux (tested with Kali / Ubuntu / Arch based systems)

Python 3.x

### Python Dependencies

pip install scapy

### System Dependencies

nmcli (NetworkManager CLI)

### IMPORTANT — Requires sudo

This tool sends raw network packets using ARP.

You must run it with root privileges:

sudo python3 monitor.py

Without sudo, Scapy will not be able to perform network scans.

## Usage

Clone repository:

git clone https://github.com/AvaneeshYajurvedi/Wifi-Network-Monitor.git

cd wifi-network-monitor

Run:

sudo python3 monitor.py

## Legal Notice

This tool is intended for:

Learning purposes

Monitoring networks you own or have permission to monitor

Do NOT use on networks without authorization.

## Possible Future Improvements

MAC vendor lookup

Real-time packet monitoring

Web dashboard

Alerts/notifications

## If you found this useful

Give the repo a star — it helps a lot.
