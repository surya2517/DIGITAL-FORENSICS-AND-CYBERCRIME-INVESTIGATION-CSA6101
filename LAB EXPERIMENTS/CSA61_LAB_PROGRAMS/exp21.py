activity = [
    "10:00 OPEN C:\\Users\\Student\\notes.txt",
    "10:05 SAVE C:\\Users\\Student\\report.docx",
    "10:10 OPEN C:\\Users\\Student\\secret.txt",
    "10:15 CLOSE C:\\Users\\Student\\notes.txt"
]
print("Recently accessed files")
for entry in activity:
    parts = entry.split()
    if len(parts) >= 3 and parts[1] == "OPEN":
        print(parts[0], "->", parts[2])
