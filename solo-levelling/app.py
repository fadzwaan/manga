import os
import requests

def download_chapters(start=100, end=200, base_url="https://www.sololevelingmangafree.com/manga/solo-leveling-chapter-"):
    os.makedirs("solo_leveling_chapters", exist_ok=True)
    
    for chapter in range(start, end + 1):
        url = f"{base_url}{chapter}/index.html"
        filename = f"solo_leveling_chapters/{chapter}.html"
        
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            with open(filename, "w", encoding="utf-8") as file:
                file.write(response.text)
            
            print(f"Downloaded: {filename}")
        except requests.exceptions.RequestException as e:
            print(f"Failed to download chapter {chapter}: {e}")

if __name__ == "__main__":
    download_chapters()