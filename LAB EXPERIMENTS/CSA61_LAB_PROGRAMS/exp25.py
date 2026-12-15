events = [
    ("2026-12-10 09:15:00", "File created: report.txt"),
    ("2026-12-10 09:20:00", "User login: student"),
    ("2026-12-10 09:25:00", "File modified: report.txt"),
    ("2026-12-10 09:10:00", "System started")
]
print("DIGITAL EVENT TIMELINE")
for timestamp, description in sorted(events):
    print(timestamp, "|", description)
