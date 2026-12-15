from datetime import datetime

case = {
    "Case ID": "DF-2026-001",
    "Evidence": "sample.log",
    "Finding": "Multiple failed login attempts",
    "Status": "Requires further investigation"
}
print("DIGITAL FORENSIC REPORT")
print("Generated:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
for key, value in case.items():
    print(f"{key}: {value}")
print("Conclusion: Suspicious activity was identified in the sample evidence.")
