# Cybersecurity — Brute-Force Detection

Reads synthetic login logs, counts failed attempts per IP, and flags any IP with 5 or more failures.

## Requirements
- Python 3.x (No external packages needed; uses only the built-in `csv` module).

## Files
- **Script:** `cybersecurity/detect_bruteforce.py`
- **Input:** `cybersecurity/login_attempts.csv`
- **Output:** `cybersecurity/security_alerts.csv`

## How to run
```bash
cd cybersecurity
python detect_bruteforce.py
