# PROJECT AURORA – AI-Powered Cyber Safety Companion (v1.0.0)

[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask 3.0+](https://img.shields.io/badge/Flask-3.0+-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![SQLite3](https://img.shields.io/badge/SQLite3-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

> **AI-Powered Cyber Safety Companion for Everyday People**  
> *Built for Engineering Project Expo Demonstration and Production Security Operations.*

---

## 📌 Project Overview

**PROJECT AURORA** is a complete, production-ready AI Cyber Safety Companion designed specifically for everyday people (students, parents, senior citizens, teachers, and small business owners). 

Unlike enterprise SOC dashboards or professional antivirus/EDR tools, Aurora combines automated threat detection, plain-English explanations, step-by-step incident recovery, cybercrime complaint generation, and multilingual AI mentoring into one unified platform.

---

## 🌟 Key Architecture & Capabilities

```
                  ┌───────────────────────────────────────────────┐
                  │          PROJECT AURORA FRONTEND              │
                  │   Landing Page | SPA Control Panel | Theme    │
                  └───────────────────────┬───────────────────────┘
                                          │ HTTP REST API
                  ┌───────────────────────▼───────────────────────┐
                  │           AI ORCHESTRATOR BRAIN               │
                  │       (services/ai_orchestrator.py)           │
                  └──────┬────────────┬─────────────┬─────────────┘
                         │            │             │
        ┌────────────────▼───┐  ┌─────▼───────┐  ┌──▼────────────────┐
        │ SECURITY ANALYZERS │  │ AI TEACHER  │  │ EMERGENCY ENGINE  │
        │ - URL Analyzer     │  │ - ChatGPT   │  │ - 1930 Helpline   │
        │ - Email Scanner    │  │   Session   │  │ - Recovery PDF    │
        │ - Malware Inspector│  │   Memory    │  │ - Complaint PDF   │
        │ - Device Auditor   │  │ - 8-Part Res│  │   Statement       │
        └────────────────────┘  └─────────────┘  └───────────────────┘
```

### 🛡️ Core Feature Modules
1. **Cyber Safety Center (Dashboard)**: Real dynamic score (0–100) calculated from actual SQLite database scan history and completed safety checklist tasks.
2. **URL Safety Check**: SSL certificate inspection, WHOIS domain creation age, DNS record checks, typosquatting heuristics, and Google Safe Browsing API integration.
3. **Email & Scam Analyzer**: Raw `.eml` header parser, SPF/DKIM validation, embedded link extractor, and panic urgency trigger scanner.
4. **Malware & File Safety Scanner**: Instant MD5 & SHA256 cryptographic hash fingerprints, VirusTotal v3 API verification, static PE/APK/PDF/ZIP inspection, and demo sample target selector.
5. **Device Security Health Auditor**: Browser connection diagnostic audit combined with user habit scoring.
6. **🚨 Emergency Mode ("I Think I Was Hacked")**: Interactive 3-step incident recovery wizard, 1930 Cybercrime Helpline guidance, bank account freeze instructions, and automated Incident Report PDF generation.
7. **Cybercrime Complaint Assistant**: Formats victim/suspect details and financial losses into an official Cybercrime Complaint Statement PDF ready for police submission (`cybercrime.gov.in`).
8. **Multilingual AI Cyber Teacher**: Context-aware ChatGPT-style conversation engine with multi-turn session memory, topic badges, and 8-section structured responses in English, Hindi, Telugu, and Tamil.
9. **Global Threat Intelligence**: Live CVE vulnerability feed, IOC search (IP/Domain/Hash), MITRE ATT&CK references, and recent attack trends.
10. **Categorized History & Export**: Categorized SQLite records with search, filter, and CSV export.
11. **Engineering Expo Presentation Suite (`Alt + D`)**: Floating Demo Control Panel, 9 built-in Demo Scenario Presets, Guided Presentation Flow (`✓`), 5/10-Min Demo Timer, Presenter Cue Cards ("Explain in 20s"), Side-by-Side Compare Results Modal, and downloadable **Export Demo Summary PDF**.
12. **Judge Mode Filter**: Toggles off low-level technical debug code to highlight high-level *Problem*, *Verdict*, *Recommendations*, and *Real-World Social Impact*.

---

## 📁 Repository Folder Structure

```
Aurora v3/
├── app.py                         # Flask Application Entry Point & Factory
├── config.py                      # Multi-Environment Configuration & Keys
├── database/
│   ├── models.py                  # SQLAlchemy Database Schema Models
│   └── db.py                      # SQLite Session Context Manager
├── services/
│   ├── ai_orchestrator.py         # Central Brain Routing Analysis Requests
│   ├── ai_cyber_teacher.py        # Context-Aware ChatGPT Mentoring Engine
│   ├── url_analyzer.py            # SSL, WHOIS, DNS & Typosquatting Engine
│   ├── email_analyzer.py          # MIME Header Parser & Urgency Scanner
│   ├── malware_analyzer.py        # Hash Fingerprinting & Static File Inspector
│   ├── device_security.py         # Browser Connection Diagnostic Auditor
│   ├── incident_recovery.py       # Prioritized Emergency Action Action Ratings
│   ├── complaint_builder.py       # Cybercrime Complaint Statement Generator
│   ├── threat_scoring.py          # Deterministic Risk & Confidence Scoring Engine
│   ├── notification_manager.py    # Educational Alert Manager
│   └── pdf_generator.py           # FPDF2 Vector PDF Generator Engine
├── routes/
│   ├── auth.py                    # Registration, Login, Session & Logout
│   ├── api_analyzer.py            # Endpoints: URL, Email, Malware, Device
│   ├── api_recovery.py            # Endpoints: Emergency Incidents & PDFs
│   ├── api_complaints.py          # Endpoints: Complaint Builder & PDFs
│   ├── api_teacher.py             # Endpoints: Conversational AI Teacher
│   ├── api_dashboard.py           # Endpoints: Real DB Security Score Calculation
│   ├── api_history.py             # Endpoints: Categorized History & CSV Export
│   ├── api_intel.py               # Endpoints: Threat Intelligence & IOC Search
│   ├── api_notifications.py       # Endpoints: Notifications Drawer
│   ├── api_settings.py            # Endpoints: Profile & Accessibility Settings
│   ├── api_expo.py                # Endpoints: Export Demo Summary PDF
│   └── main.py                    # Web Page Router & SPA Entry Point
├── static/
│   ├── css/
│   │   ├── main.css               # Design System & Cyberpunk Tokens
│   │   ├── components.css          # Demo Panel, Timer & Result Banners
│   │   └── pages.css              # Page Layouts & Cue Cards
│   └── js/
│       ├── app.js                 # SPA Navigation Router & Keyboard Shortcuts
│       ├── landing.js             # Dark Cyberpunk Landing Page Controller
│       ├── demo_mode.js           # Demo Scenario Selector & Guided Flow
│       ├── presenter_notes.js     # 20-Second Presenter Cue Cards
│       ├── compare_results.js     # Side-by-Side Compare Results Modal
│       ├── expo_summary.js        # Expo Conclusion Summary Modal
│       └── ...                    # Analyzer JS Controllers
├── templates/
│   └── index.html                 # Main Single Page Application HTML Shell
├── tests/                         # Pytest Automated Test Suite
│   ├── test_analyzers.py
│   ├── test_auth.py
│   └── test_recovery.py
├── .gitignore                     # Git Exclusions File
├── README.md                      # Complete Technical Documentation
└── requirements.txt               # Dependencies Manifest
```

---

## ⚡ Quick Start & Installation

### 1. Prerequisites
- **Python 3.10** or higher
- **pip** package manager

### 2. Installation Steps
```bash
# Clone the Repository
git clone https://github.com/your-username/project-aurora.git
cd project-aurora

# Create & Activate Virtual Environment (Optional)
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

# Install Dependencies
pip install -r requirements.txt
```

### 3. Run Application Server
```bash
python app.py
```
*App will start locally at:* **`http://127.0.0.1:5000`**

---

## 🧪 Running Automated Tests

Run the full pytest suite to verify all database, analyzer, authentication, and recovery modules:

```bash
python -m pytest tests/
```

*Expected Result: 6/6 tests passing (100% success rate).*

---

## 🎮 Presentation & Demo Shortcuts

| Shortcut | Description |
| :--- | :--- |
| `Alt + D` | Toggle Presentation Mode Floating Control Panel |
| `Alt + 1` to `9` | Instant View Navigation Shortcuts |
| `Esc` | Close Modals & Presenter Notes |

---

## 📜 License & Acknowledgments

This project is open-source and licensed under the **MIT License**.  
Developed for Engineering Project Expo Demonstration.
