from pathlib import Path

folder = Path("evidence_folder")
folder.mkdir(exist_ok=True)
(folder / "normal.txt").write_text("Normal file")
(folder / ".hidden.txt").write_text("Hidden file")
print("Directory inspection:", folder)
for item in sorted(folder.iterdir()):
    hidden = item.name.startswith(".")
    print(item.name, "->", "HIDDEN" if hidden else "VISIBLE")
