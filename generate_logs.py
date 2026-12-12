
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_FILE = BASE_DIR / "dataset" / "web-access-logs.csv"

ips = [
    "192.168.1.10", "192.168.1.11",
    "192.168.1.12", "192.168.1.13",
    "192.168.1.14", "192.168.1.15"
]

methods = ["GET", "GET", "GET", "POST", "PUT"]

paths = [
    "/", "/students", "/health",
    "/students/S101", "/about"
]

statuses = [200, 200, 200, 201, 400, 404, 500]

agents = [
    "Mozilla/5.0 Chrome",
    "Mozilla/5.0 Firefox",
    "Mozilla/5.0 Edge"
]

start = datetime(2026, 11, 17, 9, 0, 0)

with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "timestamp", "ip", "method",
        "path", "status", "bytes", "user_agent"
    ])

    for i in range(200):
        timestamp = start + timedelta(
            minutes=random.randint(0, 480)
        )

        writer.writerow([
            timestamp.strftime("%Y-%m-%d %H:%M:%S"),
            random.choice(ips),
            random.choice(methods),
            random.choice(paths),
            random.choice(statuses),
            random.randint(300, 5000),
            random.choice(agents)
        ])

print("200 access-log records created successfully!")
print("Saved to:", OUTPUT_FILE)
