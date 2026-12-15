traffic = [
    ("192.0.2.10", 443, 120),
    ("192.0.2.10", 4444, 9500),
    ("192.0.2.11", 80, 300)
]
for destination, port, sent_kb in traffic:
    print(destination, "port", port, "|", sent_kb, "KB sent")
    if port not in (80, 443) or sent_kb > 5000:
        print("  ALERT: Review unusual outbound activity")
