domain = "example.com"
dns_records = {"example.com": ["93.184.216.34"]}
print("DNS lookup for:", domain)
for address in dns_records.get(domain, []):
    print("IP address:", address)
print("Note: Sample DNS result for offline lab demonstration.")
