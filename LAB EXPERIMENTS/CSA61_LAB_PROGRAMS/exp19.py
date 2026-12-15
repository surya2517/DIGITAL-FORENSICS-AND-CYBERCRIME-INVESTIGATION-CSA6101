from pathlib import Path

names = ["photo.jpg", "invoice.pdf.exe", "report.docx", "update.txt.scr", "notes.txt"]
risky = {".exe", ".scr", ".bat", ".cmd", ".js", ".vbs"}
for name in names:
    parts = Path(name).suffixes
    suspicious = parts and parts[-1].lower() in risky and len(parts) > 1
    print(name, "->", "SUSPICIOUS DOUBLE EXTENSION" if suspicious else "No double-extension alert")
