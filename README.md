# Network Traffic Analyzer

A real-time Network Traffic Analyzer developed using Python, Scapy, Flask, and Matplotlib. The tool captures live network packets, analyzes protocols, detects common services, identifies top talkers, generates alerts, and visualizes traffic through an interactive web dashboard.

---

## Features

- Real-time packet capturing using Scapy
- TCP, UDP, and ICMP protocol analysis
- Live traffic statistics dashboard
- Top Talkers identification
- Service-based alerts (HTTP, HTTPS, SSH, FTP, SMB, etc.)
- Recent packets monitoring
- Traffic logging to file
- Automated report generation
- Protocol distribution graph
- Web-based dashboard using Flask

---

## Technologies Used

- Python
- Flask
- Scapy
- Matplotlib
- Wireshark
- Nmap
- HTML
- CSS

---

## Project Structure

```text
NetworkTrafficAnalyzer/
│
├── app.py
├── sniffer.py
├── detector.py
├── data_store.py
├── graph.py
├── requirements.txt
│
├── static/
│   ├── style.css
│   └── protocol_distribution.png
│
├── templates/
│   └── dashboard.html
│
├── traffic_log.txt
├── report.txt
└── README.md
```

## Dashboard Features

### Traffic Statistics
- Total packets captured
- TCP packet count
- UDP packet count
- ICMP packet count

### Traffic Analysis
- Top Talkers
- Live Alerts
- Recent Packets Table
- Traffic Logs
- Generated Report
- Protocol Distribution Graph

---

## Installation

### Clone Repository

```bash
git clone https://github.com/simranaway-rgb/NetworkTrafficAnalyzer.git
```

### Move into Project Directory

```bash
cd NetworkTrafficAnalyzer
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Kali:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

---

## Testing Traffic

Generate network traffic using:

### ICMP Traffic

```bash
ping 8.8.8.8
```

### Nmap Scan

```bash
nmap -sV <target-ip>
```

### Web Traffic

- Open Google
- Open YouTube
- Browse websites

---

## Use Case

This project can be used for:

- Network monitoring
- Educational purposes
- Cybersecurity learning
- Traffic analysis demonstrations
- Protocol analysis practice

---

## Future Enhancements

- Dark mode dashboard
- CSV export functionality
- Advanced intrusion detection
- GeoIP visualization
- Real-time interactive charts
- Packet filtering options

---

## Author

**Simran Shirsat**

Cybersecurity Enthusiast | Network Security | Ethical Hacking | Python Development

---

## Disclaimer

This project is intended for educational and authorized network monitoring purposes only.

## Cybersecurity Skills Demonstrated

### Network Security
- Packet Capture and Analysis
- Network Traffic Monitoring
- Protocol Inspection (TCP, UDP, ICMP)
- Service Identification
- Network Reconnaissance Detection

### Security Monitoring
- Real-Time Traffic Analysis
- Alert Generation
- Suspicious Activity Detection
- Top Talkers Analysis
- Traffic Logging and Reporting

### Blue Team Concepts
- Network Visibility
- Security Monitoring
- Traffic Baseline Analysis
- Event Logging
- Detection Engineering Fundamentals

### Tools & Technologies
- Python
- Scapy
- Flask
- Matplotlib
- Wireshark
- Nmap
- Git
- GitHub
- HTML/CSS

### Software Development Skills
- Backend Development
- Data Visualization
- Dashboard Development
- Log Management
- Report Generation
- Version Control (Git)

### Practical Cybersecurity Concepts
- Packet Sniffing
- Network Enumeration
- Traffic Profiling
- Port-Based Service Detection
- Network Monitoring Automation

---

## Key Learning Outcomes

Through this project, I gained hands-on experience in:

- Capturing and analyzing live network traffic
- Working with network protocols (TCP, UDP, ICMP)
- Developing security monitoring solutions using Python
- Building web-based dashboards for security data visualization
- Implementing logging, alerting, and reporting mechanisms
- Using industry-standard tools such as Wireshark and Nmap
- Applying network security and traffic analysis concepts in a practical environment