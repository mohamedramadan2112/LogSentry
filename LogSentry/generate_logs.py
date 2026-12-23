
from datetime import datetime, timedelta

users = ["ahmed", "mohamed", "ali", "omar", "sara"]

start_time = datetime(2026, 12, 23, 10, 0, 0)

with open("sample_auth.log", "w") as file:

    for i in range(50):
        timestamp = start_time + timedelta(minutes=i)
        username = users[i % len(users)]
        ip = f"192.168.1.{10 + (i % 10)}"

        if i < 30:
            status = "SUCCESS"
        else:
            status = "FAILED"

        log_entry = (
            f"{timestamp} username={username} "
            f"ip={ip} status={status}\n"
        )

        file.write(log_entry)

    # Add malformed entries
    file.write("This is an invalid log entry\n")
    file.write("username=ahmed ip=192.168.1.10\n")

print("50 valid logs and 2 invalid logs generated successfully!")
