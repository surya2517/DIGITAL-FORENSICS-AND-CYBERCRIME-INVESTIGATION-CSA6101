approved = {"USB-001", "USB-002"}
connections = [
    ("USB-001", "Kingston", "08:30"),
    ("USB-777", "Unknown storage", "09:15"),
    ("USB-002", "SanDisk", "10:00")
]
for device_id, name, time in connections:
    status = "AUTHORIZED" if device_id in approved else "UNAUTHORIZED - ALERT"
    print(time, "|", device_id, "|", name, "|", status)
