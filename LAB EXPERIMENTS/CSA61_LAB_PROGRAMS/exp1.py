from pathlib import Path
from datetime import datetime
import time

path = Path("evidence.txt")
path.write_text("Original evidence")
before = path.stat()
print("Before interaction")
print("Created:", datetime.fromtimestamp(before.st_ctime))
print("Modified:", datetime.fromtimestamp(before.st_mtime))
time.sleep(1)
path.write_text(path.read_text() + "\\nEvidence accessed and updated")
after = path.stat()
print("\\nAfter interaction")
print("Modified:", datetime.fromtimestamp(after.st_mtime))
print("Metadata change detected:", after.st_mtime != before.st_mtime)
