# SSH Failed Login Detection and Investigation

## 1. Project Overview

This project is a beginner-level cybersecurity project focused on detecting and investigating suspicious SSH login activities using Python.

The tool analyses authentication logs, identifies repeated failed login attempts, detects suspicious IP addresses and generates security alerts based on predefined thresholds.

## 2. Project Objectives

- Understand SSH authentication logs.
- Identify repeated failed login attempts.
- Detect potentially suspicious IP addresses.
- Assign severity levels to security alerts.
- Generate an automated security alert report.
- Practise basic SOC investigation techniques.

## 3. Technologies Used

- Python
- Visual Studio Code
- Regular Expressions (Regex)
- Linux SSH Authentication Logs
- Git and GitHub

## 4. Project Features

- Automatically analyses SSH authentication logs.
- Counts failed login attempts.
- Identifies frequently targeted usernames.
- Tracks source IP addresses.
- Detects successful login attempts.
- Assigns Low, Medium and High severity levels.
- Generates security alerts.
- Saves alerts into a text report.

## 5. Project Structure

```text
01-Failed-Login-Detection/
├── sample-logs/
│   └── auth.log
├── investigations/
│   └── investigation-report.md
├── reports/
│   └── security-alerts.txt
├── screenshots/
├── detect-failed-logins.py
└── README.md
```

## 6. How to Run the Project

1. Clone or download this repository.
2. Open the project folder in Visual Studio Code.
3. Ensure Python is installed.
4. Open the VS Code terminal.
5. Run the following command:

```bash
python detect_failed_logins.py
```

6. View the generated alerts in `reports/security-alerts.txt`.

## 7. Detection Rules

| Failed Attempts | Severity |
|---|---|
| 1–2 | Low |
| 3–4 | Medium |
| 5 or more | High |

Only Medium and High alerts are displayed in the current version.

## 8. Learning Outcomes

Through this project, I gained practical experience in:

- Analysing authentication logs.
- Understanding brute-force attack patterns.
- Using Python for basic security automation.
- Creating simple detection rules.
- Investigating suspicious login activities.
- Generating and documenting security alerts.

## 9. Disclaimer

This project uses simulated authentication logs and reserved documentation IP addresses for educational purposes. It is not intended for monitoring real systems or identifying actual attackers.

## 10. Future Improvements

- Integrate the detection tool with a SIEM platform such as Wazuh.
- Add automated email notifications.
- Support multiple authentication log formats.
- Improve detection rules and alert reporting.