from pathlib import Path

storage = b"JUNKDATA" + bytes.fromhex("FFD8FF") + b"JPEG_CONTENT" + b"NOISE" + b"%PDF-" + b"PDF_CONTENT"
Path("storage.bin").write_bytes(storage)
data = Path("storage.bin").read_bytes()
patterns = {b"\\xff\\xd8\\xff": "JPEG", b"%PDF-": "PDF"}
print("Scanning storage.bin...")
for signature, label in patterns.items():
    position = data.find(signature)
    if position >= 0:
        print(f"Recoverable {label} signature found at byte offset {position}")
    else:
        print(f"{label} signature not found")
print("Simulation complete; recovery requires intact file data.")
