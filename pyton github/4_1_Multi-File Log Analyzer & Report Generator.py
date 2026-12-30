
from datetime import datetime
from collections import Counter
import re

logs = [
    "2026-12-01 09:00:00 INFO Server started",
    "2026-12-01 09:02:00 INFO User login",
    "2026-12-01 09:03:00 WARNING High memory usage",
    "2026-12-01 09:04:00 ERROR Database failed",
    "2026-12-01 09:05:00 INFO Retry started",
    "2026-12-01 09:06:00 INFO Database restored",
    "2026-12-01 09:07:00 WARNING Disk space low",
    "2026-12-01 09:08:00 ERROR File write failed",
    "2026-12-01 09:09:00 INFO Backup started",
    "2026-12-01 09:10:00 INFO Backup completed",
    "2026-12-01 09:11:00 INFO User logout",
    "2026-12-01 09:12:00 WARNING Slow response",
    "2026-12-01 09:13:00 ERROR Service unavailable",
    "2026-12-01 09:14:00 INFO Service restarted",
    "2026-12-01 09:15:00 INFO Health check passed",
    "2026-12-01 09:16:00 WARNING CPU usage high",
    "2026-12-01 09:17:00 INFO Request processed",
    "2026-12-01 09:18:00 ERROR Invalid request",
    "2026-12-01 09:19:00 INFO Request completed",
    "2026-12-01 09:20:00 INFO Server running"
]

with open("server.log", "w") as f:
    f.write("\n".join(logs))

with open("server.log", "r") as f:
    lines = f.readlines()

levels = Counter()
words = Counter()

for line in lines:
    match = re.search(r"\b(INFO|WARNING|ERROR)\b", line)

    if match:
        levels[match.group()] += 1

    words.update(re.findall(r"[A-Za-z]+", line.lower()))

report = [
    "SERVER LOG REPORT",
    f"Total Lines: {len(lines)}",
    f"Total Words: {sum(len(line.split()) for line in lines)}",
    f"Total Characters: {sum(len(line) for line in lines)}",
    f"Severity Counts: {dict(levels)}",
    f"Top 5 Words: {words.most_common(5)}"
]

with open("report.txt", "w") as f:
    f.write("\n".join(report))

with open("audit.txt", "a") as f:
    f.write(f"Executed at {datetime.now()}\n")

print("\n".join(report))
print("Files generated successfully")
