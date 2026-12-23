
import re

log_file = "sample_auth.log"

pattern = r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) username=(?P<username>\w+) ip=(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) status=(?P<status>SUCCESS|FAILED)"

# Store parsed logs
parsed_logs = []

# Count invalid lines
invalid_lines = 0

# Read the log file
with open(log_file, "r") as file:
    for line in file:
        match = re.fullmatch(pattern, line.strip())

        if match:
            log_entry = {
                "timestamp": match.group("timestamp"),
                "username": match.group("username"),
                "ip": match.group("ip"),
                "status": match.group("status")
            }

            parsed_logs.append(log_entry)

        else:
            invalid_lines += 1

# Count login results
successful_logins = 0
failed_logins = 0

for log in parsed_logs:
    if log["status"] == "SUCCESS":
        successful_logins += 1

    elif log["status"] == "FAILED":
        failed_logins += 1



total_lines = len(parsed_logs) + invalid_lines

print("\n========== LOG ANALYSIS REPORT ==========")

print("Total Lines:", total_lines)
print("Valid Logs:", len(parsed_logs))
print("Successful Logins:", successful_logins)
print("Failed Logins:", failed_logins)
print("Invalid Lines:", invalid_lines)

print("=========================================")
