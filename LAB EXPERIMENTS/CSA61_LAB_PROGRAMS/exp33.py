from collections import Counter

packets = ["198.51.100.8"] * 12 + ["192.0.2.4"] * 2 + ["203.0.113.7"]
counts = Counter(packets)
print("Packet source analysis")
for ip, count in counts.items():
    print(ip, "->", count, "packets")
    if count >= 10:
        print("  ALERT: Possible DoS traffic pattern")
