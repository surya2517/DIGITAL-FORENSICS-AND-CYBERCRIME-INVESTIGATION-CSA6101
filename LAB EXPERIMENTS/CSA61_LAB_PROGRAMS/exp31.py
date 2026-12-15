from collections import Counter

logs = [
    ("10.0.0.5", "BLOCK"), ("10.0.0.5", "BLOCK"),
    ("10.0.0.8", "ALLOW"), ("10.0.0.5", "BLOCK"),
    ("10.0.0.9", "BLOCK")
]
blocked = Counter(ip for ip, action in logs if action == "BLOCK")
print("Firewall blocked connection summary")
for ip, count in blocked.items():
    print(ip, ":", count, "blocked attempts")
    if count >= 3:
        print("  ALERT: Repeated unauthorized access attempts")
