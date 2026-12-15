from pathlib import Path
import time

folder = Path("watched_folder")
folder.mkdir(exist_ok=True)
file = folder / "record.txt"
events = []
file.write_text("Initial data")
events.append("CREATED: record.txt")
file.write_text("Updated data")
events.append("MODIFIED: record.txt")
file.read_text()
events.append("ACCESSED: record.txt")
file.unlink()
events.append("DELETED: record.txt")
print("Folder activity log")
for event in events:
    print(time.strftime("%H:%M:%S"), event)
