from PIL import Image
from PIL.ExifTags import TAGS
from pathlib import Path

image_path = Path("sample.jpg")
image = Image.new("RGB", (100, 100), "white")
image.save(image_path)
with Image.open(image_path) as photo:
    print("File:", image_path.name)
    print("Format:", photo.format)
    print("Size:", photo.size)
    print("Mode:", photo.mode)
    exif = photo.getexif()
    if exif:
        for key, value in exif.items():
            print(TAGS.get(key, key), ":", value)
    else:
        print("No EXIF metadata found")
