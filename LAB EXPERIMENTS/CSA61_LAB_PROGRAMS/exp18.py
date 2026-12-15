from pathlib import Path
import hashlib

files = {"evidence_A.txt": "same evidence", "evidence_B.txt": "same evidence", "evidence_C.txt": "different data"}
groups = {}
for name, content in files.items():
    path = Path(name)
    path.write_text(content)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    groups.setdefault(digest, []).append(name)
for digest, names in groups.items():
    print("Hash:", digest[:16] + "...")
    print("Files:", ", ".join(names))
    if len(names) > 1:
        print("DUPLICATE EVIDENCE DETECTED")
