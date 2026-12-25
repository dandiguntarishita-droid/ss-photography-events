
from pathlib import Path
from PIL import Image, ImageOps
import random
import json
import shutil

SOURCE = Path("public/images/pdf-extracted")
DEST = Path("public/images/gallery")
SRC = Path("src")

services = [
    {"id": "traditional-photography", "name": "Traditional Photography"},
    {"id": "traditional-videography", "name": "Traditional Videography"},
    {"id": "candid-photography", "name": "Candid Photography"},
    {"id": "cinematic-videography", "name": "Cinematic Videography"},
    {"id": "drone-coverage", "name": "Drone Coverage"},
    {"id": "led-wall-live-streaming", "name": "LED Wall & Live Streaming"},
    {"id": "albums-photo-frames", "name": "Albums & Photo Frames"},
]

if not SOURCE.exists():
    raise SystemExit(
        "Source folder not found: public/images/pdf-extracted"
    )

DEST.mkdir(parents=True, exist_ok=True)
SRC.mkdir(parents=True, exist_ok=True)

# Remove only images created by this script during earlier runs.
for old_file in DEST.glob("photo-*.jpg"):
    old_file.unlink()

photos = [
    file for file in SOURCE.rglob("*")
    if file.is_file()
]

random.shuffle(photos)

gallery = []
saved_files = []

for photo in photos:
    try:
        with Image.open(photo) as original:
            image = ImageOps.exif_transpose(original)
            image = image.convert("RGB")

            number = len(gallery) + 1
            filename = f"photo-{number:03d}.jpg"
            output_path = DEST / filename

            image.save(
                output_path,
                "JPEG",
                quality=94,
                optimize=True
            )

        service = services[(number - 1) % len(services)]

        gallery.append({
            "id": number,
            "src": f"/images/gallery/{filename}",
            "title": f"Captured Moment {number:03d}",
            "category": service["name"],
            "serviceId": service["id"]
        })

        saved_files.append(output_path)
        print(f"Added: {photo.name}")

    except Exception as error:
        print(f"Skipped {photo.name}: {error}")

if not gallery:
    raise SystemExit("No usable photographs were found.")

# Create JSON data for React.
json_path = SRC / "galleryData.json"

with open(json_path, "w", encoding="utf-8") as file:
    json.dump(gallery, file, indent=2)

# Supply the existing hero and about image paths too.
shutil.copy2(saved_files[0], Path("public/images/hero.jpg"))
about_image = saved_files[1] if len(saved_files) > 1 else saved_files[0]
shutil.copy2(about_image, Path("public/images/about.jpg"))

print("\n----------------------------------")
print(f"SUCCESS: {len(gallery)} photographs prepared.")
print(f"Service galleries: {len(services)}")
print(f"Gallery folder: {DEST}")
print(f"React data file: {json_path}")
print("----------------------------------")
