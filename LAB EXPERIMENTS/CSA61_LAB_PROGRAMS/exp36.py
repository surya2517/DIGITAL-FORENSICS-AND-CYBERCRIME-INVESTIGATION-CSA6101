import re
from pathlib import Path

text = "Contact admin@example.com. Visit https://example.org/login and host 192.0.2.10."
Path("evidence_text.txt").write_text(text)
data = Path("evidence_text.txt").read_text()
patterns = {
    "URLs": r"https?://[\\w.-]+(?:/[\\w./-]*)?",
    "Email addresses": r"[\\w.-]+@[\\w.-]+\\.\\w+",
    "IPv4 addresses": r"\\b(?:\\d{1,3}\\.){3}\\d{1,3}\\b",
    "Domain names": r"\\b(?:[a-zA-Z0-9-]+\\.)+[a-zA-Z]{2,}\\b"
}
for label, pattern in patterns.items():
    print(label + ":")
    for match in sorted(set(re.findall(pattern, data))):
        print(" ", match)
