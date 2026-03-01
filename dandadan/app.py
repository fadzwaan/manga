import os
import requests
from bs4 import BeautifulSoup
from PIL import Image
from io import BytesIO

# Base URL
BASE_URL = "https://dandadan.net/manga/dandadan-chapter-{}"

# Output directory
OUTPUT_DIR = "dandadan_pdfs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Loop chapters
for chapter in range(113, 114):
    url = BASE_URL.format(chapter)
    print(f"Downloading Chapter {chapter}: {url}")

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except Exception as e:
        print(f"❌ Failed to fetch Chapter {chapter}: {e}")
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    # Find all images inside the manga reading area
    images = soup.select("img")
    img_urls = [img["src"] for img in images if img.get("src") and "dandadan" in img["src"]]

    if not img_urls:
        print(f"⚠️ No images found for Chapter {chapter}")
        continue

    pil_images = []
    for img_url in img_urls:
        try:
            img_data = requests.get(img_url, timeout=10).content
            img = Image.open(BytesIO(img_data)).convert("RGB")
            pil_images.append(img)
        except Exception as e:
            print(f"⚠️ Failed to download image {img_url}: {e}")

    if pil_images:
        pdf_path = os.path.join(OUTPUT_DIR, f"dandadan_chapter_{chapter}.pdf")
        pil_images[0].save(pdf_path, save_all=True, append_images=pil_images[1:])
        print(f"✅ Saved {pdf_path}")
    else:
        print(f"⚠️ No valid images for Chapter {chapter}")

