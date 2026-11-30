
## Detection Rule

An IP address# Mini SOC Log Analyzer

A beginner-friendly Python project that analyzes authentication logs
and identifies potentially suspicious login activity.

## Features

- Counts successful login attempts
- Counts failed login attempts
- Detects IP addresses with repeated failed logins
- Identifies invalid log entries
- Generates a simple security report

## Detection Rule

An IP address is flagged when it generates 3 or more failed login attempts.

## Requirements

- Python 3

## Usage

Run:

python3 analyzer.py

## Project Files

- analyzer.py — Log analysis and detection engine
- sample_logs.txt — Sample authentication events
- .gitignore — Excludes unnecessary Python cache files

## Disclaimer

Uses fictional sample logs for educational purposes.

## testing results

all 7 test cases were executed and passed successfully
