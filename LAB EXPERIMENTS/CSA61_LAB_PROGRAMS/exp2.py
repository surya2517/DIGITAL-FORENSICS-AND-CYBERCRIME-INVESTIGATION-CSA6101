import hashlib
from pathlib import Path
import shutil

source = Path("evidence.txt")
copy = Path("evidence_copy.txt")
source.write_text("Digital evidence for chain of custody")

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

original_hash = sha256(source)
shutil.copy2(source, copy)
copy_hash = sha256(copy)
print("Original SHA-256:", original_hash)
print("Copy SHA-256:    ", copy_hash)
print("Chain of custody:", "VERIFIED" if original_hash == copy_hash else "FAILED")
