import hashlib
from pathlib import Path

file = Path("important.txt")
file.write_text("Original approved content")
baseline = hashlib.sha256(file.read_bytes()).hexdigest()
print("Baseline SHA-256:", baseline)
file.write_text("Unexpected changed content")
current = hashlib.sha256(file.read_bytes()).hexdigest()
print("Current SHA-256: ", current)
print("File status:", "MODIFIED - ALERT" if current != baseline else "UNCHANGED")
