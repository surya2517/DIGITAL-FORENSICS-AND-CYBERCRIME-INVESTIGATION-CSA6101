from pathlib import Path
from datetime import datetime

file = Path("metadata_sample.txt")
file.write_text("Metadata examination sample")
info = file.stat()
print("File name:", file.name)
print("File size:", info.st_size, "bytes")
print("Creation time:", datetime.fromtimestamp(info.st_ctime))
print("Modified time:", datetime.fromtimestamp(info.st_mtime))
print("Access time:", datetime.fromtimestamp(info.st_atime))
