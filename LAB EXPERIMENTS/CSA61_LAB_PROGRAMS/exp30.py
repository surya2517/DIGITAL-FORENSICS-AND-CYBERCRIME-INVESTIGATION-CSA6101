threat_indicators = {"203.0.113.10", "198.51.100.25"}
log_ips = ["192.0.2.5", "203.0.113.10", "198.51.100.25", "192.0.2.8"]
print("Threat indicator matching")
for ip in log_ips:
    if ip in threat_indicators:
        print(ip, "-> MATCH: Suspicious indicator")
    else:
        print(ip, "-> No match")
