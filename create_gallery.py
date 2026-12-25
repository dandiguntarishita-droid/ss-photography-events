from pathlib import Path
import json
import shutil

source = Path("public/images/pdf-extracted")
destination = Path("public/images/gallery")
destination.mkdir(parents=True, exist_ok=True)

extensions = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}

photos = sorted(
    p for p in source.rglob("*")
    if p.is_file() and p.suffix.lower() in extensions
)

gallery = []

for index, photo in enumerate(photos, start=1):
    target = destination / f"photo-{index:03d}{photo.suffix.lower()}"
    shutil.copy2(photo, target)

    gallery.append({
        "id": index,
        "src": f"/images/gallery/{target.name}",
        "name": f"SS Photography {index}"
    })

Path("src/galleryData.json").write_text(
    json.dumps(gallery, indent=2),
    encoding="utf-8"
)

print(f"Successfully prepared {len(gallery)} photographs!")