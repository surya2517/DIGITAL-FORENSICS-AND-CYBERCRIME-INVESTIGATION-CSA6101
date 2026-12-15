from collections import Counter

events = [
    (4625, "student"), (4625, "admin"), (4625, "student"),
    (4624, "student"), (4625, "student"), (4625, "admin")
]
failed = Counter(user for event_id, user in events if event_id == 4625)
print("Windows Security Event Log Analysis")
for user, count in failed.items():
    print(f"User: {user} | Failed logins: {count}")
    if count >= 3:
        print("  ALERT: Repeated failed login attempts")
