from collections import Counter

attempts = [
    ("10.1.1.5", "FAIL"), ("10.1.1.5", "FAIL"),
    ("10.1.1.5", "FAIL"), ("10.1.1.8", "SUCCESS"),
    ("10.1.1.9", "FAIL"), ("10.1.1.5", "FAIL")
]
counts = Counter(ip for ip, status in attempts if status == "FAIL")
for ip, count in counts.items():
    print(ip, "failed attempts:", count)
    if count >= 3:
        print("  ALERT: Possible password attack")
