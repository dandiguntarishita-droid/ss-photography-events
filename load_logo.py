
from pathlib import Path
from tkinter import Tk, filedialog, messagebox
from PIL import Image, ImageOps

BASE = Path(__file__).resolve().parent
DESTINATION = BASE / "public" / "images" / "ss-logo.png"

# Open image selection window
root = Tk()
root.withdraw()
root.attributes("-topmost", True)

selected_file = filedialog.askopenfilename(
    title="Select Original SS Photography Logo",
    filetypes=[
        ("Image Files", "*.png *.jpg *.jpeg *.webp *.bmp"),
        ("All Files", "*.*")
    ]
)

if not selected_file:
    print("No logo selected.")
    root.destroy()
    raise SystemExit

try:
    with Image.open(selected_file) as original:
        image = ImageOps.exif_transpose(original)

        # Preserve transparency when available.
        if "A" in image.getbands():
            image = image.convert("RGBA")
        else:
            image = image.convert("RGB")

        DESTINATION.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        image.save(DESTINATION, "PNG")

    print("\nSS Photography logo loaded successfully!")
    print(f"Saved location: {DESTINATION}")

    messagebox.showinfo(
        "Logo Imported",
        "Your original logo has been added to the website!"
    )

except Exception as error:
    print(f"Error loading logo: {error}")
    messagebox.showerror("Logo Error", str(error))

finally:
    root.destroy()
