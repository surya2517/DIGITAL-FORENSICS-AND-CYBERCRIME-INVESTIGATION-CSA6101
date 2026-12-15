from pathlib import Path
import hashlib

source = Path("disk_image.bin")
target = Path("disk_image_copy.bin")
source.write_bytes(bytes(range(256)) * 4)
data = source.read_bytes()
target.write_bytes(data)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

print("Source size:", source.stat().st_size, "bytes")
print("Copy size:", target.stat().st_size, "bytes")
print("Source hash:", digest(source))
print("Copy hash:  ", digest(target))
print("Integrity:", "MATCH" if digest(source) == digest(target) else "MISMATCH")
