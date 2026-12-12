
import csv
from collections import Counter
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = BASE_DIR / "dataset" / "web-access-logs.csv"
REPORT_FILE = BASE_DIR / "dataset" / "analysis_report.txt"

total = 0
successful = 0
errors_4xx = 0
errors_5xx = 0

pages = Counter()
hours = Counter()
visitors = set()

with LOG_FILE.open("r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total += 1

        ip = row["ip"]
        page = row["path"]
        status = int(row["status"])

        visitors.add(ip)
        pages[page] += 1

        if 200 <= status < 400:
            successful += 1
        elif 400 <= status < 500:
            errors_4xx += 1
        elif 500 <= status < 600:
            errors_5xx += 1

        log_time = datetime.strptime(
            row["timestamp"], "%Y-%m-%d %H:%M:%S"
        )
        hours[log_time.strftime("%H:00")] += 1

report = []
report.append("AWS ACCESS LOG ANALYSIS")
report.append("=======================")
report.append(f"Total Requests: {total}")
report.append(f"Successful Requests: {successful}")
report.append(f"4xx Errors: {errors_4xx}")
report.append(f"5xx Errors: {errors_5xx}")
report.append(f"Unique Visitors: {len(visitors)}")

report.append("\nMost Visited Pages:")
for page, count in pages.most_common():
    report.append(f"{page}: {count}")

report.append("\nPeak Traffic Hour:")
report.append(hours.most_common(1)[0][0] if hours else "N/A")

output = "\n".join(report)

print(output)

with REPORT_FILE.open("w", encoding="utf-8") as file:
    file.write(output)

print("\nReport saved successfully!")
