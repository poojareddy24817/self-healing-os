🧠 Self-Healing OS (Windows)

An Intelligent System Reliability & Auto-Recovery Engine

🔍 Overview

Self-Healing OS is a Windows-based system monitoring and recovery engine that continuously observes system health (CPU, Memory, Disk), detects abnormal behavior, diagnoses root causes, and initiates safe self-healing actions.

This project simulates real-world SRE / DevOps monitoring agents used in production systems.

🚀 Key Features

✅ Real-time CPU, Memory, Disk monitoring

⚠️ Intelligent threshold-based anomaly detection

🧠 Root-cause diagnosis (top resource-consuming processes)

🩺 Safe self-healing mechanism with confirmation flag

📊 Live CLI Dashboard (real-time visualization)

📝 Persistent system logging (production-style logs)

🔐 Safety-first design (no blind auto-kill)

🛠️ Tech Stack

Language: Python 3

Libraries: psutil

Platform: Windows

Concepts:

System Monitoring

Fault Detection

Self-Healing Systems

DevOps / SRE Principles

📁 Project Structure
self-healing-os/
│
├── monitor/              # CPU, memory, disk monitors
├── detector/             # Anomaly detection logic
├── healer/               # Safe recovery actions
├── dashboard/            # Live CLI dashboard
├── logs/                 # Persistent system logs
│
├── main.py               # Central controller
├── requirements.txt
└── README.md

▶️ How to Run
pip install psutil
python main.py


To run dashboard:

python dashboard/terminal_ui.py

📊 Sample Output
CPU: 34%
Memory: 88%
Disk: 3%
STATUS: HEALING
Root Cause: msedgewebview2.exe

💡 Why This Project Is Different

Unlike typical monitoring scripts, this project:

Separates monitoring, detection, and healing

Implements safe automation

Follows industry-grade system reliability thinking

This is inspired by how real DevOps & SRE tools work, not tutorials.

🎯 Use Cases

DevOps & SRE learning

System reliability research

Resource-aware automation

Internship & portfolio demonstration

👩‍💻 Author

Pooja Reddy
B.Tech CSE | System Reliability & DevOps Enthusiast