activities = [
    ("09:00", "report.docx", "MODIFIED"),
    ("09:01", "photo.jpg.locked", "CREATED"),
    ("09:01", "notes.txt.locked", "CREATED"),
    ("09:02", "data.xlsx.locked", "CREATED")
]
changed = [name for _, name, action in activities if name.endswith(".locked") and action == "CREATED"]
print("File activity analysis")
for time, name, action in activities:
    print(time, action, name)
if len(changed) >= 2:
    print("ALERT: Ransomware-like mass extension change detected")
