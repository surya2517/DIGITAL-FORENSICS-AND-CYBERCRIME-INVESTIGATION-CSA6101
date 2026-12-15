record = {
    "Domain Name": "example.com",
    "Registrar": "Example Registrar",
    "Creation Date": "1995-08-14",
    "Expiry Date": "2027-08-13",
    "Name Servers": ["a.iana-servers.net", "b.iana-servers.net"]
}
print("WHOIS LOOKUP - SAMPLE DATA")
for field, value in record.items():
    print(field + ":", ", ".join(value) if isinstance(value, list) else value)
print("Note: Demonstration data only; not a live WHOIS response.")
