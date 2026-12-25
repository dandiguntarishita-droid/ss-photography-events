
from pathlib import Path
from PIL import Image, ImageOps, ImageTk, ImageDraw
import tkinter as tk
from tkinter import ttk, messagebox
import json
import shutil

# =============================================
# SS PHOTOGRAPHY - SCROLLABLE PHOTO ORGANISER
# =============================================

BASE = Path(__file__).resolve().parent

SOURCE = BASE / "public" / "images" / "pdf-extracted"
OUTPUT = BASE / "public" / "images" / "organized"
PROGRESS_FILE = BASE / "photo_sort_progress.json"
GALLERY_FILE = BASE / "src" / "galleryData.json"

CATEGORIES = [
    ("weddings", "Weddings"),
    ("baby-showers", "Baby Showers"),
    ("cinematic-photography", "Cinematic Photography"),
    ("baby-kids-milestone-photography",
     "Baby & Kids Milestone Photography"),
    ("traditional-photography", "Traditional Photography"),
]

EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".webp",
    ".bmp", ".tif", ".tiff"
}

CATEGORY_IDS = {item[0] for item in CATEGORIES}
CATEGORY_NAMES = {item[0]: item[1] for item in CATEGORIES}
NAME_TO_ID = {item[1]: item[0] for item in CATEGORIES}

# =============================================
# FIND PHOTOS
# =============================================

if not SOURCE.exists():
    raise SystemExit(f"Photo folder not found: {SOURCE}")

photos = sorted(
    [
        p for p in SOURCE.rglob("*")
        if p.is_file() and p.suffix.lower() in EXTENSIONS
    ],
    key=lambda p: str(p).lower()
)

if not photos:
    raise SystemExit("No photographs found.")

# =============================================
# LOAD PROGRESS
# =============================================

try:
    progress = (
        json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
        if PROGRESS_FILE.exists()
        else {}
    )
except (OSError, json.JSONDecodeError):
    progress = {}

if not isinstance(progress, dict):
    progress = {}

valid_keys = {
    p.relative_to(SOURCE).as_posix() for p in photos
}

progress = {
    key: value
    for key, value in progress.items()
    if key in valid_keys and value in CATEGORY_IDS
}


def save_progress():
    PROGRESS_FILE.write_text(
        json.dumps(progress, indent=2),
        encoding="utf-8"
    )


# =============================================
# BUILD WEBSITE GALLERY
# =============================================

def build_website_gallery():
    assigned = []

    for photo in photos:
        key = photo.relative_to(SOURCE).as_posix()
        category = progress.get(key)

        if category in CATEGORY_IDS:
            assigned.append((photo, category))

    if not assigned:
        return 0, ["No photographs have been categorised yet."]

    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)

    OUTPUT.mkdir(parents=True, exist_ok=True)

    gallery_data = []
    errors = []

    for number, (photo, category) in enumerate(
        assigned, start=1
    ):
        folder = OUTPUT / category
        folder.mkdir(parents=True, exist_ok=True)

        filename = f"photo-{number:03d}.jpg"
        destination = folder / filename

        try:
            with Image.open(photo) as original:
                image = ImageOps.exif_transpose(original)
                image = image.convert("RGB")
                image.save(
                    destination,
                    "JPEG",
                    quality=94,
                    optimize=True
                )

            gallery_data.append({
                "id": number,
                "src": f"/images/organized/{category}/{filename}",
                "title": f"Captured Moment {number:03d}",
                "category": CATEGORY_NAMES[category],
                "serviceId": category
            })

        except Exception as error:
            errors.append(f"{photo.name}: {error}")

    GALLERY_FILE.parent.mkdir(parents=True, exist_ok=True)

    GALLERY_FILE.write_text(
        json.dumps(gallery_data, indent=2),
        encoding="utf-8"
    )

    return len(gallery_data), errors


# =============================================
# MAIN WINDOW
# =============================================

root = tk.Tk()
root.title("SS Photography & Events - Photo Organiser")
root.geometry("1350x900")
root.minsize(800, 550)
root.configure(bg="#101010")

try:
    root.state("zoomed")
except tk.TclError:
    pass

root.grid_columnconfigure(0, weight=1)
root.grid_rowconfigure(1, weight=1)

# =============================================
# HEADER
# =============================================

header = tk.Frame(root, bg="#101010")
header.grid(row=0, column=0, sticky="ew", padx=20, pady=12)
header.grid_columnconfigure(0, weight=1)

tk.Label(
    header,
    text="SS PHOTOGRAPHY & EVENTS",
    font=("Georgia", 23, "bold"),
    fg="#d7b77b",
    bg="#101010"
).grid(row=0, column=0, sticky="w")

tk.Label(
    header,
    text="COMPLETE PHOTOGRAPHY COLLECTION",
    font=("Arial", 9),
    fg="#aaaaaa",
    bg="#101010"
).grid(row=1, column=0, sticky="w", pady=4)

status_label = tk.Label(
    header,
    text="",
    font=("Arial", 10, "bold"),
    fg="#d7b77b",
    bg="#101010"
)
status_label.grid(row=2, column=0, sticky="w", pady=7)

# =============================================
# GALLERY CONTAINER
# =============================================

gallery_container = tk.Frame(root, bg="#101010")
gallery_container.grid(
    row=1, column=0,
    sticky="nsew",
    padx=15, pady=5
)

gallery_container.grid_rowconfigure(0, weight=1)
gallery_container.grid_columnconfigure(0, weight=1)

canvas = tk.Canvas(
    gallery_container,
    bg="#101010",
    highlightthickness=0,
    borderwidth=0,
    yscrollincrement=35
)

scrollbar = ttk.Scrollbar(
    gallery_container,
    orient="vertical",
    command=canvas.yview
)

canvas.configure(
    yscrollcommand=scrollbar.set
)

canvas.grid(row=0, column=0, sticky="nsew")
scrollbar.grid(row=0, column=1, sticky="ns")

photo_grid = tk.Frame(canvas, bg="#101010")

canvas_window = canvas.create_window(
    (0, 0),
    window=photo_grid,
    anchor="nw"
)


# =============================================
# UPDATE SCROLL AREA
# =============================================

def update_scroll_region(event=None):
    canvas.configure(
        scrollregion=canvas.bbox("all")
    )


def resize_photo_grid(event):
    canvas.itemconfigure(
        canvas_window,
        width=event.width
    )
    canvas.after_idle(update_scroll_region)


photo_grid.bind(
    "<Configure>",
    update_scroll_region
)

canvas.bind(
    "<Configure>",
    resize_photo_grid
)


# =============================================
# UNIVERSAL MOUSE WHEEL SCROLLING
# =============================================

def mouse_wheel(event):
    # Scroll only when the pointer is inside the gallery.
    x = root.winfo_pointerx()
    y = root.winfo_pointery()

    left = canvas.winfo_rootx()
    top = canvas.winfo_rooty()
    right = left + canvas.winfo_width()
    bottom = top + canvas.winfo_height()

    if not (left <= x <= right and top <= y <= bottom):
        return

    if getattr(event, "delta", 0):
        direction = -1 if event.delta > 0 else 1
        canvas.yview_scroll(direction * 3, "units")
        return "break"


def mouse_wheel_linux_up(event):
    canvas.yview_scroll(-3, "units")
    return "break"


def mouse_wheel_linux_down(event):
    canvas.yview_scroll(3, "units")
    return "break"


# Bind wheel events globally, including when over photo cards.
root.bind_all("<MouseWheel>", mouse_wheel)
root.bind_all("<Button-4>", mouse_wheel_linux_up)
root.bind_all("<Button-5>", mouse_wheel_linux_down)


# =============================================
# STATUS COUNTER
# =============================================

def update_status():
    completed = len(progress)
    remaining = len(photos) - completed

    status_label.config(
        text=(
            f"TOTAL PHOTOS: {len(photos)}   |   "
            f"ORGANISED: {completed}   |   "
            f"NOT SORTED: {remaining}"
        )
    )


# =============================================
# PHOTO THUMBNAILS
# =============================================

thumbnail_references = []


def make_thumbnail(photo):
    try:
        with Image.open(photo) as original:
            image = ImageOps.exif_transpose(original)
            image = image.convert("RGB")

            image.thumbnail(
                (230, 150),
                Image.Resampling.LANCZOS
            )

            background = Image.new(
                "RGB", (230, 150), "#252525"
            )

            x = (230 - image.width) // 2
            y = (150 - image.height) // 2

            background.paste(image, (x, y))

        return ImageTk.PhotoImage(background)

    except Exception:
        placeholder = Image.new(
            "RGB", (230, 150), "#252525"
        )
        draw = ImageDraw.Draw(placeholder)
        draw.text((65, 70), "PREVIEW ERROR", fill="#d7b77b")
        return ImageTk.PhotoImage(placeholder)


# =============================================
# SAVE CATEGORY CHANGES
# =============================================

def category_changed(key, variable):
    selected = variable.get()

    if selected == "Not sorted":
        progress.pop(key, None)
    else:
        progress[key] = NAME_TO_ID[selected]

    save_progress()
    update_status()


# =============================================
# CREATE ALL PHOTO CARDS
# =============================================

def create_photo_cards():
    columns = 4

    for column in range(columns):
        photo_grid.grid_columnconfigure(
            column,
            weight=1,
            uniform="photo"
        )

    for index, photo in enumerate(photos):
        key = photo.relative_to(SOURCE).as_posix()

        row = index // columns
        column = index % columns

        card = tk.Frame(
            photo_grid,
            bg="#1b1b1b",
            highlightbackground="#6f5735",
            highlightthickness=1,
            padx=8,
            pady=8
        )

        card.grid(
            row=row,
            column=column,
            sticky="nsew",
            padx=7,
            pady=8
        )

        # Thumbnail
        thumbnail = make_thumbnail(photo)
        thumbnail_references.append(thumbnail)

        tk.Label(
            card,
            image=thumbnail,
            bg="#1b1b1b"
        ).pack(fill="x", pady=(0, 7))

        tk.Label(
            card,
            text=f"PHOTO {index + 1:03d}",
            fg="#d7b77b",
            bg="#1b1b1b",
            font=("Arial", 10, "bold")
        ).pack(anchor="w")

        tk.Label(
            card,
            text=photo.name[:30],
            fg="#bbbbbb",
            bg="#1b1b1b",
            font=("Arial", 8)
        ).pack(anchor="w", pady=(2, 7))

        current_id = progress.get(key)
        current_name = CATEGORY_NAMES.get(
            current_id,
            "Not sorted"
        )

        variable = tk.StringVar(value=current_name)

        dropdown = ttk.Combobox(
            card,
            textvariable=variable,
            values=[
                "Not sorted",
                *[item[1] for item in CATEGORIES]
            ],
            state="readonly",
            width=30
        )

        dropdown.pack(fill="x")

        dropdown.bind(
            "<<ComboboxSelected>>",
            lambda event, k=key, v=variable:
                category_changed(k, v)
        )


# =============================================
# BUILD WEBSITE BUTTON
# =============================================

def build_action():
    save_progress()

    total, errors = build_website_gallery()

    if total == 0:
        messagebox.showwarning(
            "No organised photos",
            "Choose a category for at least one photo first."
        )
        return

    update_status()

    message = (
        "WEBSITE GALLERIES CREATED SUCCESSFULLY!\n\n"
        f"Photographs included: {total}\n"
        "Categories: 5\n\n"
        "Updated file:\nsrc/galleryData.json"
    )

    if errors:
        message += f"\nConversion errors: {len(errors)}"

    messagebox.showinfo(
        "SS Photography & Events",
        message
    )


# =============================================
# FOOTER
# =============================================

footer = tk.Frame(root, bg="#171717")
footer.grid(
    row=2, column=0,
    sticky="ew",
    padx=15, pady=8
)

tk.Label(
    footer,
    text="SCROLL OVER THE PHOTOS OR USE THE RIGHT SCROLLBAR TO SEE ALL IMAGES",
    font=("Arial", 9, "bold"),
    fg="#d7b77b",
    bg="#171717"
).pack(side="left", padx=10, pady=10)

tk.Button(
    footer,
    text="BUILD WEBSITE GALLERIES",
    font=("Arial", 10, "bold"),
    bg="#c9a66b",
    fg="#111111",
    activebackground="#e6c98e",
    relief="flat",
    padx=18,
    pady=10,
    cursor="hand2",
    command=build_action
).pack(side="right", padx=10, pady=5)


# =============================================
# CLOSE AND SAVE
# =============================================

def close_window():
    save_progress()
    root.destroy()


root.protocol(
    "WM_DELETE_WINDOW",
    close_window
)


# =============================================
# START
# =============================================

print("-----------------------------------")
print("SS PHOTOGRAPHY PHOTO ORGANISER")
print("-----------------------------------")
print(f"Photos found: {len(photos)}")
print(f"Already organised: {len(progress)}")
print(f"Remaining: {len(photos) - len(progress)}")
print("-----------------------------------")

create_photo_cards()
update_status()

root.update_idletasks()
canvas.configure(scrollregion=canvas.bbox("all"))
canvas.yview_moveto(0)

root.mainloop()
