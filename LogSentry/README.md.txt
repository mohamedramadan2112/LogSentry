# LogSentry – Authentication Log Analyzer

## Project Overview
LogSentry is a beginner-friendly Python project designed to analyze authentication log files. It extracts important information from login events and generates a summary report.

## Features
- Reads authentication logs line by line.
- Extracts timestamps, usernames, IP addresses, and login statuses using Regular Expressions.
- Stores parsed log entries in Python dictionaries.
- Counts successful and failed login attempts.
- Detects and skips malformed log entries without crashing.
- Generates a summary report.

## Technologies Used
- Python 3
- Regular Expressions (re module)
- File Handling
- Dictionaries and Lists

## Project Structure
```text
LogSentry/
├── sample_auth.log
├── logsentry.py
├── generate_logs.py
├── README.md
└── Screenshots/
```

## How to Run

1. Make sure Python 3 is installed.
2. Clone or download this repository.
3. Open the project folder in your terminal.
4. Generate the sample logs:

```bash
python generate_logs.py
```

5. Run the analyzer:

```bash
python logsentry.py
```

## Sample Analysis Results

The generated sample dataset contains:

- Total Lines: 52
- Valid Logs: 50
- Successful Logins: 30
- Failed Logins: 20
- Invalid Lines: 2

## Ethical and Legal Notice

Scanning or attacking systems that you do not own or have written permission to test is illegal.

This project uses only generated sample authentication logs and fictional users and IP addresses. It does not access or analyze real systems.

## Author
Cybersecurity Student | Aspiring SOC Analyst