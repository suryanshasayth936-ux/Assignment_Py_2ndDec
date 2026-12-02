from pypdf import PdfReader
from PIL import Image
from pytesseract import pytesseract
from pathlib import Path

path = Path("/Users/suryanshasayth/Desktop/python/Sample pdf/digital.pdf")
output_folder = Path("output/images")
output_folder.mkdir(parents=True, exist_ok=True)

reader = PdfReader(path)
print(f"Number of pages in PDF: {len(reader.pages)}")
print("Extracting images from {path} and saving to {output_folder}")

with open(path, "w", encoding="utf-8") as file:
    for pagge_num, page in enumerate(reader.pages, start=1):
        images = page.images
        for image_index, image in enumerate(images):
            image_path = output_folder / f"page_{pagge_num + 1}_image_{image_index + 1}.png"
            with open(image_path, "wb") as img_file:
                img_file.write(image.data)
            print(f"Saved image to {image_path}")