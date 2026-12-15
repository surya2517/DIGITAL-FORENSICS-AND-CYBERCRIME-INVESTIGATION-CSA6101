import os
import stat
from pathlib import Path

file = Path("permission_sample.txt")
file.write_text("Permission test")
try:
    file.chmod(0o666)
except OSError:
    pass
mode = stat.S_IMODE(file.stat().st_mode)
print("File:", file.name)
print("Permission mode:", oct(mode))
if mode & stat.S_IWOTH:
    print("ALERT: File is writable by everyone")
else:
    print("No world-writable permission detected")
