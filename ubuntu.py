import os
import requests
from urllib.parse import urlparse
from pathlib import Path

def fetch_image():
    try:
        url=input("https://www.bbc.com/weather/articles/cjdke4e8ge4o").strip()
        if not url.lower().startswith(("http://","https://")):
            print("Invalid URL. Must start with http:// or https://")
            return
        save_dir=Path("Fetched_Images")
        save_dir.mkdir(exist_ok=True)
        response=requests.get(url, stream=True,timeout=10)
        response.raise_for_status()
        parsed_url=urlparse(url)
        filename=os.path.basename(parsed_url.path)or "downloaded_image.jpg"
        save_path=save_dir/filename
        
        with open(save_path,"wb")as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)
                print(f"Image saved successfully at {save_path}")
            except requests.exceptions.RequestExceptin as e:
print (f"Network error:{e}")
except Exceptin as e:
print(f"Something went wrong:{e}")
if__name__=="__main__":
fetch_image()