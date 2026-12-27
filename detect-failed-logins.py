
import re
from collections import Counter
from pathlib import Path
from datetime import datetime

# Alert configuration
ALERT_THRESHOLD = 5

log_file = Path("sample-logs/auth.log")

ip_attempts = Counter()
username_attempts = Counter()
successful_logins = []

total_failed = 0

with log_file.open("r") as file:
    for line in file:

        # Detect failed login attempts
        failed_match = re.search(
            r"Failed password for (?:invalid user )?(\S+) from (\S+)",
            line
        )

        if failed_match:
            username = failed_match.group(1)
            ip_address = failed_match.group(2)

            total_failed += 1
            ip_attempts[ip_address] += 1
            username_attempts[username] += 1

        # Detect successful login attempts
        success_match = re.search(
            r"Accepted password for (\S+) from (\S+)",
            line
        )

        if success_match:
            username = success_match.group(1)
            ip_address = success_match.group(2)

            successful_logins.append((username, ip_address))




# Display log analysis results
print("\n=== SSH SECURITY LOG ANALYSIS ===")

print("\nTotal failed login attempts:", total_failed)

print("\nFailed attempts by IP:")
for ip, count in ip_attempts.most_common():
    print(ip, ":", count)

print("\nTargeted usernames:")
for username, count in username_attempts.most_common():
    print(username, ":", count)

print("\nSuccessful logins:")
for username, ip in successful_logins:
    print(username, "from", ip)


# Generate security alerts
print("\n=== SECURITY ALERTS ===")

alert_report = []

for ip, count in ip_attempts.items():

    if count >= 5:
        severity = "HIGH"
    elif count >= 3:
        severity = "MEDIUM"
    else:
        severity = "LOW"

    if severity != "LOW":
        alert_message = (
            f"[{severity} ALERT] Suspicious activity from {ip} "
            f"| Failed attempts: {count}"
        )

        print(alert_message)
        alert_report.append(alert_message)

# Save alerts into a text file
report_file = Path("reports/security-alerts.txt")

with report_file.open("w") as file:
    file.write("SSH SECURITY ALERT REPORT\n")
    file.write("Generated: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    file.write("\n\n")

    for alert in alert_report:
        file.write(alert + "\n")

print("\nAlert report saved successfully!")


