# Linux Login Analyzer

A beginner cybersecurity project written in Python that analyzes Linux authentication logs (`auth.log`) to detect failed SSH login attempts, identify suspicious IP addresses, and report targeted usernames.

---

## Features

- Detects failed SSH login attempts
- Counts total failed logins
- Counts failed attempts per IP address
- Counts failed attempts per username
- Detects suspicious IP addresses
- Displays IPs sorted by attack frequency
- Modular Python project structure

---

## Project Structure

```
linux-login-analyzer/
│
├── analyzer.py
├── parser.py
├── report.py
├── constants.py
├── auth.log
└── README.md
```
## Screenshot

![Linux Login Analyzer Output](screenshots/report.png)
---

## How it Works

1. Reads the Linux authentication log.
2. Detects failed SSH login attempts.
3. Extracts usernames and IP addresses.
4. Counts failed attempts.
5. Generates a summary report.

---

## Sample Output

```text
===================== REPORT =====================

Failed logins : 4

Suspicious IPs :
None Detected

IP Attempts

192.168.64.1 -> 2
192.168.64.2 -> 1
10.0.0.5 -> 1

Targeted Users

wazuh-user -> 2
admin -> 1
root -> 1
```

---

## Skills Demonstrated

- Python
- Linux
- Cybersecurity
- Log Analysis
- Dictionaries
- File Handling
- Modular Programming

---

## Future Improvements

- Detect successful logins
- Support invalid user logs
- Export reports to JSON
- Use Regex for more reliable parsing
- Add unit tests

---

## Author

Built by Tanishq Singh Tomar while learning Cybersecurity and Python.