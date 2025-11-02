# lab-scripts

Small SOC / cybersecurity lab tools.

## 📁 Files
- **parser.py** — extracts and summarizes suspicious patterns from authentication or system logs.  
- **tcp_scanner.py** — lightweight TCP port scanner for lab testing and learning.

---

## ⚙️ Usage

### 🔹 parser.py
This script scans a log file and prints security-related alerts (failed logins, unauthorized access, malware, disk usage warnings, etc.)

**Example command:**
```bash
python3 parser.py --input sample_log.txt

python3 tcp_scanner.py --host 192.168.0.10 --ports 1-1024
