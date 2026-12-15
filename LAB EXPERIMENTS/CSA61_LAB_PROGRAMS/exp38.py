records = [
    ("FILE", "Created executable in Temp folder"),
    ("PROCESS", "Unknown process launched"),
    ("NETWORK", "Connection to unfamiliar external host"),
    ("FILE", "System document modified")
]
print("MALWARE ACTIVITY ANALYSIS")
for category, detail in records:
    print(category, ":", detail)
    if category in ("PROCESS", "NETWORK") or "Temp" in detail:
        print("  FLAG: Suspicious behaviour for investigation")
