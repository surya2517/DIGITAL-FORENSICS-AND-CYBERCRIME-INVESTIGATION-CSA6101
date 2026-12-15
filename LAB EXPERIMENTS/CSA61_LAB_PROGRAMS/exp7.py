from pathlib import Path

signatures = {
    bytes.fromhex("FFD8FF"): "JPEG image",
    bytes.fromhex("89504E470D0A1A0A"): "PNG image",
    b"%PDF-": "PDF document",
    b"GIF8": "GIF image",
    b"PK\\x03\\x04": "ZIP archive"
}
sample = Path("unknown_file.bin")
sample.write_bytes(bytes.fromhex("89504E470D0A1A0A") + b"sample")
header = sample.read_bytes()[:8]
found = next((kind for magic, kind in signatures.items() if header.startswith(magic)), "Unknown")
print("File:", sample.name)
print("Header:", header.hex().upper())
print("Detected type:", found)
