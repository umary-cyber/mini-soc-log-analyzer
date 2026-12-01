# Mini SOC Log Analyzer

A beginner-friendly Python-based SOC project that analyzes authentication logs and detects suspicious login activity.

## Features

- Counts successful login attempts.
- Counts failed login attempts.
- Detects suspicious IP addresses.
- Identifies invalid log entries.
- Calculates failed login percentage.
- Generates a security report.

## Detection Rule

An IP address is flagged when it generates 3 or more failed login attempts.

## Technologies

- Python 3
- Kali Linux
- Git & GitHub

## Usage

```bash
python3 analyzer.py
```

## Project Structure

```text
mini-soc-log-analyzer/
├── analyzer.py
├── sample_logs.txt
├── testcases.md
├── screenshots/
├── README.md
└── .gitignore
```

## Sample Results

- Total valid events: 15
- Successful logins: 6
- Failed logins: 9
- Invalid entries: 1
- Suspicious IP: 192.168.1.15
- Failed attempts: 5

## Disclaimer

This project uses fictional authentication logs for educational purposes. It is designed to demonstrate basic SOC log analysis and threat detection.

## Author

Umar — Cybersecurity Student
