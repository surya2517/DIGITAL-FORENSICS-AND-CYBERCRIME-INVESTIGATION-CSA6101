from datetime import datetime

records = [
    ("2026-12-11 11:20", "Alert received by SOC"),
    ("2026-12-11 11:25", "Evidence log collected"),
    ("2026-12-11 11:32", "Suspicious IP identified"),
    ("2026-12-11 11:45", "Affected host isolated")
]
print("INCIDENT RESPONSE TIMELINE")
for timestamp, action in sorted(records, key=lambda item: datetime.strptime(item[0], "%Y-%m-%d %H:%M")):
    print(timestamp, "|", action)
