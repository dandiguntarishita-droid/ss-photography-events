
from pathlib import Path
from PIL import Image, ImageOps
import sys

base = Path(__file__).resolve().parent

source_folder = base / "ss_photography_nellore"
destination_folder = base / "public" / "images"

destination_folder.mkdir(parents=True, exist_ok=True)

extensions = {".jpg", ".jpeg", ".png", ".webp"}

if not source_folder.exists():
    sys.exit(
        "Instagram download folder not found. "
        "Run the Instaloader command first."
    )

pictures = [
    file for file in source_folder.rglob("*")
    if file.is_file() and file.suffix.lower() in extensions
]

if not pictures:
    sys.exit("No Instagram profile picture found.")

# Instaloader's profile-pic-only download should
# provide the profile picture in this folder.
logo = max(pictures, key=lambda p: p.stat().st_mtime)

destination = destination_folder / "ss-logo.jpg"

with Image.open(logo) as original:
    image = ImageOps.exif_transpose(original)
    image = image.convert("RGB")
    image.save(destination, "JPEG", quality=96)

print("Instagram profile picture saved successfully!")
print(f"Logo location: {destination}")
```

Save and run:

```cmd
py save_instagram_logo.py
```

## Step 3 — Add the logo to your website

Open:

```cmd
notepad src\index.css
```

Append this at the bottom:

<CodeBlock language="css" editable>
/* SS PHOTOGRAPHY - OFFICIAL INSTAGRAM LOGO */

.brand-icon {
  display: inline-block !important;
  flex-shrink: 0;
  width: 64px !important;
  height: 64px !important;
  min-width: 64px;
  font-size: 0 !important;
  color: transparent !important;
  background-image: url("/images/ss-logo.jpg");
  background-position: center;
  background-repeat: no-repeat;
  background-size: contain;
  border-radius: 0 !important;
  overflow: hidden;
}

/* Footer logo */
.footer-brand {
  font-size: 0;
}

.footer-brand::before {
  content: "";
  display: inline-block;
  width: 65px;
  height: 65px;
  vertical-align: middle;
  background-image: url("/images/ss-logo.jpg");
  background-position: center;
  background-repeat: no-repeat;
  background-size: contain;
}

.footer-brand span {
  font-size: 12px;
}
