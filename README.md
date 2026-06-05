# 🔐 Network Traffic Analyser Dashboard

A Python and Flask web dashboard that analyses Wireshark network packet 
captures and visualises traffic statistics in real time.

Built as part of my Bachelor of Information Technology at Deakin University,
applying skills from Network Forensics (SIT327) and Cyber Security Analytics 
(SIT384).

## 📊 Features
- Displays total packets captured and data transferred
- Protocol breakdown with visual bar charts (QUIC, TCP, TLS, DNS and more)
- Top source and destination IP addresses
- Clean dark-themed responsive dashboard

## 🛠️ Technologies Used
- Python 3
- PyShark (packet analysis)
- Pandas (data processing)
- Flask (web framework)
- HTML & CSS (dashboard interface)
- Wireshark (network capture)

## 🚀 How to Run
1. Install dependencies:
   pip install pyshark pandas flask
2. Add your Wireshark capture file as capture.pcapng
3. Run the app:
   py app.py
4. Open your browser at https://network-traffic-dashboard.onrender.com


## 📚 Skills Demonstrated
- Network traffic analysis and packet inspection
- Python data processing and analysis
- Web dashboard development
- Cyber security fundamentals
