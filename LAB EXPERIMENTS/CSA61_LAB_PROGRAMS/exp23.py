processes = [
    ("explorer.exe", "C:\\Windows\\explorer.exe"),
    ("powershell.exe", "C:\\Users\\Public\\powershell.exe"),
    ("notepad.exe", "C:\\Windows\\System32\\notepad.exe"),
    ("unknown.exe", "C:\\Temp\\unknown.exe")
]
for name, path in processes:
    suspicious = path.lower().startswith(("c:\\users\\public", "c:\\temp"))
    print(name, "|", path)
    if suspicious:
        print("  ALERT: Review process location")
