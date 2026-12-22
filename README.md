# AutoShield 🛡️

**A Python-based Automotive Cybersecurity Intrusion Detection System (IDS)**

AutoShield is a beginner-built automotive cybersecurity project designed to simulate CAN-bus communication, collect vehicle-network messages, store traffic records, and identify potentially suspicious activity.

The project aims to explore defensive security monitoring for automotive communication networks.

## 🚀 Current Features

- Synthetic CAN message generation.
- TCP-based local communication bridge.
- CAN message collection and processing.
- SQLite database storage.
- Detection of unknown CAN IDs.
- Basic message-frequency anomaly detection.
- Configurable detection thresholds.

## 🏗️ Architecture

```text
+----------------------+
|   CAN Simulator      |
|  Synthetic Messages  |
+----------+-----------+
           |
           | TCP / JSON
           v
+----------------------+
|   CAN Collector      |
|  Message Processing  |
+----------+-----------+
           |
           v
+----------------------+
|   SQLite Database    |
|   Traffic Storage    |
+----------+-----------+
           |
           v
+----------------------+
|   Detection Engine   |
|  Rule-Based Analysis |
+----------+-----------+
           |
           v
+----------------------+
|   Security Alerts    |
+----------------------+
```

## 🛠️ Technology Stack

- Python 3
- SQLite
- TCP/IP sockets
- JSON
- Git and GitHub
- Linux / Ubuntu

## 📁 Project Structure

```text
AutoShield/
├── src/
│   ├── collector/
│   │   ├── can_collector.py
│   │   └── database.py
│   ├── detection/
│   │   └── detection_engine.py
│   └── simulation/
│       └── can_simulator.py
├── tests/
├── data/
├── docs/
├── reports/
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/whomrrobot8/AutoShield.git
cd AutoShield
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies if required:

```bash
pip install -r requirements.txt
```

## ▶️ Running AutoShield

Open three terminal windows.

**Terminal 1 — Start the collector**

```bash
python src/collector/can_collector.py
```

**Terminal 2 — Start the simulator**

```bash
python src/simulation/can_simulator.py
```

**Terminal 3 — Run the detection engine**

```bash
python src/detection/detection_engine.py
```

The detection engine analyzes recent stored messages and reports suspicious activity.

## 🔍 Detection Capabilities

### 1. Unknown CAN ID Detection

Identifies CAN IDs that are not included in the configured allowlist.

### 2. Message Frequency Detection

Identifies CAN IDs exceeding the configured message-frequency threshold.

## 🧪 Example Detection Result

```text
========== AUTOSHIELD IDS ==========
Messages analyzed: 1

SECURITY ALERTS:
[ALERT] UNKNOWN CAN ID: 0x666
====================================
```

## ⚠️ Current Limitations

- Uses synthetic CAN traffic rather than real vehicle traffic.
- Uses a local TCP bridge instead of a physical CAN interface.
- Detection is currently rule-based.
- Detection thresholds are demonstration values and require calibration.
- The detection engine currently performs single-run analysis rather than continuous monitoring.
- Not validated for deployment in real vehicles.

## 🔮 Future Development

- Continuous CAN traffic monitoring.
- More advanced anomaly detection.
- Payload analysis.
- Persistent security alert management.
- Automated testing.
- FastAPI-based monitoring dashboard.
- Integration with realistic automotive communication datasets.
- Support for real CAN interfaces in an appropriate Linux environment.

## 🎯 Project Goal

To develop AutoShield into a more advanced automotive cybersecurity monitoring platform through practical experimentation, defensive security engineering, and continuous development.

## 👨‍💻 Author

**Mohd Subhan**

Computer Science Student | Cybersecurity & Automotive Technology Enthusiast

---

*AutoShield is an educational cybersecurity research project. It is not intended for deployment in production vehicles.*
