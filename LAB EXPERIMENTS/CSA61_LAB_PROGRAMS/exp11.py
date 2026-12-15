from collections import defaultdict

records = [
    ("10.0.0.8", 22), ("10.0.0.8", 23), ("10.0.0.8", 80),
    ("10.0.0.8", 443), ("10.0.0.8", 3389), ("10.0.0.9", 80)
]
ports = defaultdict(set)
for source, destination_port in records:
    ports[source].add(destination_port)
for source, found in ports.items():
    print(source, "contacted ports:", sorted(found))
    if len(found) >= 5:
        print("  ALERT: Possible port scanning")
