# 🛡️ Windows Event Log Security Analyzer

A Python-based tool that parses Windows EVTX logs, filters high-value security events, and exports them in a structured format.  
Designed for SOC analysts, blue teamers, and anyone learning log analysis.

---

## 🚀 Features
- Extract and parse EVTX files  
- Filter critical security events (e.g., failed logons, PowerShell usage, USB events, process creation)  
- Export results as **JSON** or **CSV**  
- Signature-based detection (optional Sigma rule support)  
- CLI-based interactive interface  

---

## 📂 Supported Events
| Event ID | Description |
|---------|-------------|
| 4625 | Failed logon attempt |
| 4688 | Process creation |
| 1102 | Security log cleared |
| 4104 | PowerShell script execution |
| 4720 | User account creation |
| 4663 | File access |

---

## 🛠️ Installation
```bash
git clone https://github.com/yourname/eventlog-analyzer
cd eventlog-analyzer
pip install -r requirements.txt
