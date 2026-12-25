import os
import random
from pathlib import Path
from PIL import Image

SOURCE = Path("public/images/pdf-extracted")
DEST = Path("public/images")

categories = {
    "hero.jpg": "hero",
    "about.jpg": "about",
    "weddings/wedding1.jpg": "weddings",
    "weddings/wedding2.jpg": "weddings",
    "weddings/wedding3.jpg": "weddings",
    "candid/candid1.jpg": "candid",
    "candid/candid2.jpg": "candid",
    "events/event1.jpg": "events",
    "events/event2.jpg": "events",
    "portraits/portrait1.jpg": "portraits",
}

extensions = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}

photos = [
    p for p in SOURCE.rglob("*")
    if p.is_file() and p.suffix.lower() in extensions
]

if len(photos) < len(categories):
    print("Not enough photographs found!")
    exit()

random.shuffle(photos)

for (filename, category), photo in zip(categories.items(), photos):
    destination = DEST / filename
    destination.parent.mkdir(parents=True, exist_ok=True)

    try:
        with Image.open(photo) as img:
            img = img.convert("RGB")
            img.save(destination, "JPEG", quality=93, optimize=True)

        print(f"Added: {filename}")

    except Exception as error:
        print(f"Skipped {photo.name}: {error}")

print("\nYour website photographs have been organized!")