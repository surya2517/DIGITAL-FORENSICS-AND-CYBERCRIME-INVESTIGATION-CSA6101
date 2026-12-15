log = [
    ("09:04:12", "Suspicious process started"),
    ("09:04:20", "Multiple files renamed"),
    ("09:04:31", "Ransom note created"),
    ("09:04:45", "Unusual outbound connection")
]
print("INCIDENT EVENT RECONSTRUCTION")
for timestamp, event in sorted(log):
    print(timestamp, "-", event)
print("Assessment: Events are consistent with a simulated ransomware incident.")
