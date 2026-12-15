import hashlib
from pathlib import Path

path = Path("evidence.txt")
path.write_text("Digital evidence sample")
data = path.read_bytes()
for algorithm in ("md5", "sha1", "sha256"):
    print(algorithm.upper() + ":", hashlib.new(algorithm, data).hexdigest())
