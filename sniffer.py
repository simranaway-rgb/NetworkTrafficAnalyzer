from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP, ICMP
from datetime import datetime
import matplotlib.pyplot as plt

from data_store import (
    traffic_stats,
    top_talkers,
    alerts,
    recent_packets
)

# Interesting ports to monitor
interesting_ports = {
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    80: "HTTP",
    139: "SMB",
    445: "SMB",
    443: "HTTPS"
}

# Statistics counters
tcp_count = 0
udp_count = 0
icmp_count = 0
packet_count = 0

# Top Talkers
ip_counter = {}

# Scan Detection
scan_counter = {}

def generate_graph():

    labels = ["TCP", "UDP", "ICMP"]

    sizes = [
        traffic_stats["tcp"],
        traffic_stats["udp"],
        traffic_stats["icmp"]
    ]

    if sum(sizes) == 0:
        sizes = [1, 1, 1]

    plt.figure(figsize=(6, 6))

    plt.pie(
        sizes,
        labels=labels,
        autopct="%1.1f%%"
    )

    plt.title("Protocol Distribution")

    plt.savefig("static/protocol_distribution.png")

    plt.close()

def save_report():

    with open("report.txt", "w") as file:

        file.write("NETWORK TRAFFIC ANALYSIS REPORT\n")
        file.write("=" * 50 + "\n\n")

        file.write(
            f"Capture Time: "
            f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        )

        file.write("TRAFFIC STATISTICS\n")
        file.write("-" * 30 + "\n")

        file.write(f"Total Packets : {packet_count}\n")
        file.write(f"TCP Packets   : {tcp_count}\n")
        file.write(f"UDP Packets   : {udp_count}\n")
        file.write(f"ICMP Packets  : {icmp_count}\n\n")

        file.write("TOP TALKERS\n")
        file.write("-" * 30 + "\n")

        sorted_ips = sorted(
            ip_counter.items(),
            key=lambda x: x[1],
            reverse=True
        )

        for ip, count in sorted_ips[:5]:
            file.write(f"{ip} : {count} packets\n")

        file.write("\n")

        file.write("RECENT ALERTS\n")
        file.write("-" * 30 + "\n")

        if alerts:

            for alert in alerts[-10:]:
                file.write(f"- {alert}\n")

        else:

            file.write("No alerts detected.\n")

        file.write("\n")

        file.write("TRAFFIC ANALYSIS SUMMARY\n")
        file.write("-" * 30 + "\n")

        dominant_protocol = "TCP"

        if udp_count > tcp_count and udp_count > icmp_count:
            dominant_protocol = "UDP"

        elif icmp_count > tcp_count and icmp_count > udp_count:
            dominant_protocol = "ICMP"

        file.write(
            f"The network capture processed "
            f"{packet_count} packets.\n"
        )

        file.write(
            f"The dominant protocol observed was "
            f"{dominant_protocol}.\n"
        )

        file.write(
            "Top talkers were identified and "
            "monitored successfully.\n"
        )

        file.write(
            "Suspicious service traffic and "
            "possible scanning activities were "
            "detected using predefined rules.\n"
        )

        for ip, count in sorted_ips[:5]:
            file.write(f"{ip}: {count} packets\n")


def packet_callback(packet):

    global tcp_count
    global udp_count
    global icmp_count
    global packet_count
    global ip_counter
    global scan_counter

    if packet.haslayer(IP):

        packet_count += 1
        traffic_stats["total_packets"] += 1

        timestamp = datetime.now().strftime(
             "%H:%M:%S"
        )

        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        # Top Talkers
        if src_ip not in ip_counter:
            ip_counter[src_ip] = 0

        ip_counter[src_ip] += 1
        top_talkers[src_ip] = ip_counter[src_ip]

        # Scan Detection
        if src_ip not in scan_counter:
            scan_counter[src_ip] = 0

        scan_counter[src_ip] += 1

        protocol = "OTHER"
        port = "N/A"

        # Protocol Detection

        if packet.haslayer(TCP):

            protocol = "TCP"
            port = packet[TCP].dport

            tcp_count += 1
            traffic_stats["tcp"] += 1

        elif packet.haslayer(UDP):

            protocol = "UDP"
            port = packet[UDP].dport

            udp_count += 1
            traffic_stats["udp"] += 1

        elif packet.haslayer(ICMP):

            protocol = "ICMP"

            icmp_count += 1
            traffic_stats["icmp"] += 1

        # Display Packet

        print(
            f"[{timestamp}] "
            f"{src_ip} ---> {dst_ip} | "
            f"{protocol} | Port: {port}"
        )

        # Save Log

        with open("traffic_log.txt", "a") as file:

            file.write(
                f"[{timestamp}] "
                f"{src_ip} ---> {dst_ip} | "
                f"{protocol} | Port: {port}\n"
            )

        # Recent Packets

        packet_info = {
            "time": timestamp,
            "src": src_ip,
            "dst": dst_ip,
            "protocol": protocol,
            "port": port
        }

        recent_packets.insert(0, packet_info)
        print("Recent Packets:", len(recent_packets))

        if len(recent_packets) > 10:
            recent_packets.pop()

        # Port Alerts

        if port in interesting_ports:

            alert_msg = (
                f"{interesting_ports[port]} "
                f"traffic detected on Port {port}"
            )

            print(f"[ALERT] {alert_msg}")

            alerts.insert(0, alert_msg)

            if len(alerts) > 10:
                alerts.pop()

        # Scan Detection Alert

        if scan_counter[src_ip] % 100 == 0:

            warning_msg = (
                f"Possible scanning activity "
                f"detected from {src_ip}"
            )

            print(f"[WARNING] {warning_msg}")

            alerts.insert(0, warning_msg)

            if len(alerts) > 10:
                alerts.pop()

        # Statistics Every 20 Packets

        if packet_count % 20 == 0:

            print("\n===== TRAFFIC STATISTICS =====")
            print(f"Total Packets : {packet_count}")
            print(f"TCP Packets   : {tcp_count}")
            print(f"UDP Packets   : {udp_count}")
            print(f"ICMP Packets  : {icmp_count}")
            print("==============================\n")

        # Update report every 50 packets

        if packet_count % 50 == 0:
         save_report()
         generate_graph()

        # Top Talkers Every 50 Packets

        if packet_count % 50 == 0:

            print("\n===== TOP TALKERS =====")

            sorted_ips = sorted(
                ip_counter.items(),
                key=lambda x: x[1],
                reverse=True
            )

            for ip, count in sorted_ips[:5]:
                print(f"{ip} : {count} packets")

            print("========================\n")


def start_sniffer():

    print("====================================")
    print(" Network Traffic Analyzer Started")
    print(" Capturing packets...")
    print("====================================\n")

    save_report()
    generate_graph()

    sniff(
        prn=packet_callback,
        store=False
    )