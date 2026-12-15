from collections import Counter

log = [
    "192.168.1.10 FAIL", "192.168.1.11 SUCCESS",
    "192.168.1.10 FAIL", "192.168.1.10 FAIL",
    "10.0.0.5 FAIL", "192.168.1.10 FAIL"
]
failures = Counter(line.split()[0] for line in log if line.endswith("FAIL"))
print("Failed login summary")
for ip, count in failures.items():
    print(f"{ip}: {count} failures")
    if count >= 3:
        print("  ALERT: Possible brute-force activity")
