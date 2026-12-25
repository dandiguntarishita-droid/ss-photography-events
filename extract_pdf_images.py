import fitz
import os
import tkinter as tk
from tkinter import filedialog, messagebox

root = tk.Tk()
root.withdraw()

pdf_files = filedialog.askopenfilenames(
    title="Select SS Photography PDF files",
    filetypes=[("PDF Files", "*.pdf")]
)

if not pdf_files:
    print("No PDF selected.")
    exit()

output_folder = os.path.join(
    "public", "images", "pdf-extracted"
)

os.makedirs(output_folder, exist_ok=True)

count = 0

for pdf_file in pdf_files:
    document = fitz.open(pdf_file)
    pdf_name = os.path.splitext(
        os.path.basename(pdf_file)
    )[0]

    for page_number, page in enumerate(document):
        images = page.get_images(full=True)

        for image_number, image in enumerate(images):
            xref = image[0]
            extracted = document.extract_image(xref)

            extension = extracted["ext"]
            image_data = extracted["image"]

            filename = (
                f"{pdf_name}_page{page_number + 1}_"
                f"image{image_number + 1}.{extension}"
            )

            filepath = os.path.join(output_folder, filename)

            with open(filepath, "wb") as image_file:
                image_file.write(image_data)

            count += 1

    document.close()

print(f"\nExtraction completed! {count} images extracted.")
print(f"Images saved in: {output_folder}")

os.startfile(os.path.abspath(output_folder))