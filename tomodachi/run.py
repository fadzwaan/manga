import os
import sys
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from PIL import Image
from io import BytesIO


def download_chapter(chapter_number):
    base_url = f"https://tomodachigame.online/manga/tomodachi-game-chapter-{chapter_number}/"
    folder_name = str(chapter_number)

    # Create folder
    os.makedirs(folder_name, exist_ok=True)

    print(f"[+] Fetching page: {base_url}")
    response = requests.get(base_url)
    if response.status_code != 200:
        print("[-] Failed to fetch the chapter page.")
        return

    soup = BeautifulSoup(response.text, "html.parser")

    # Find all images inside content area
    images = soup.find_all("img")

    image_files = []
    index = 1

    print("[+] Downloading images...")

    for img in images:
        img_url = img.get("src")

        if not img_url:
            continue

        # Skip small icons or irrelevant images
        if "logo" in img_url.lower() or "avatar" in img_url.lower():
            continue

        try:
            img_url = urljoin(base_url, img_url)
            img_response = requests.get(img_url)

            if img_response.status_code == 200:
                image_path = os.path.join(folder_name, f"{index:03}.jpg")

                with open(image_path, "wb") as f:
                    f.write(img_response.content)

                print(f"[+] Saved: {image_path}")
                image_files.append(image_path)
                index += 1

        except Exception as e:
            print(f"[-] Error downloading {img_url}: {e}")

    if not image_files:
        print("[-] No images found.")
        return

    print("[+] Creating PDF...")

    # Convert images to PDF
    image_list = []
    for img_path in image_files:
        image = Image.open(img_path).convert("RGB")
        image_list.append(image)

    pdf_path = os.path.join(folder_name, f"{chapter_number}.pdf")

    if image_list:
        first_image = image_list[0]
        remaining_images = image_list[1:]
        first_image.save(pdf_path, save_all=True, append_images=remaining_images)

    print(f"[+] PDF created: {pdf_path}")
    print("[✓] Done!")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python run.py <chapter_number>")
        sys.exit(1)

    chapter = sys.argv[1]
    download_chapter(chapter)