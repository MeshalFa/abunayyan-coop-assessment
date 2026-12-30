import csv

INPUT_FILE = "login_attempts.csv"
ALERTS_FILE = "security_alerts.csv"
MAX_FAILURES = 5

sample_logins = [
    ["2026-12-28 09:00:00", "192.168.1.10", "success"],
    ["2026-12-28 09:01:00", "192.168.1.10", "failure"],
    ["2026-12-28 09:02:00", "192.168.1.25", "success"],
    ["2026-12-28 09:03:00", "10.0.0.5", "failure"],
    ["2026-12-28 09:04:00", "10.0.0.5", "failure"],
    ["2026-12-28 09:05:00", "10.0.0.5", "failure"],
    ["2026-12-28 09:06:00", "10.0.0.5", "failure"],
    ["2026-12-28 09:07:00", "10.0.0.5", "failure"],
    ["2026-12-28 09:08:00", "172.16.0.8", "failure"],
    ["2026-12-28 09:09:00", "172.16.0.8", "failure"],
    ["2026-12-28 09:10:00", "172.16.0.8", "failure"],
    ["2026-12-28 09:11:00", "172.16.0.8", "failure"],
    ["2026-12-28 09:12:00", "172.16.0.8", "failure"],
    ["2026-12-28 09:13:00", "172.16.0.8", "failure"],
]

with open(INPUT_FILE, "w") as file:
    writer = csv.writer(file)
    writer.writerow(["timestamp", "ip_address", "outcome"])
    writer.writerows(sample_logins)

failure_counts = {}

with open(INPUT_FILE, "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row["outcome"] == "failure":
            ip = row["ip_address"]
            if ip in failure_counts:
                failure_counts[ip] += 1
            else:
                failure_counts[ip] = 1

with open(ALERTS_FILE, "w") as file:
    writer = csv.writer(file)
    writer.writerow(["ip_address", "failed_attempts", "status"])

    for ip, count in failure_counts.items():
        if count >= MAX_FAILURES:
            writer.writerow([ip, count, "FLAGGED"])
            print(f"ALERT: {ip} has {count} failed login attempts.")
        else:
            print(f"OK: {ip} has {count} failed login attempt(s).")