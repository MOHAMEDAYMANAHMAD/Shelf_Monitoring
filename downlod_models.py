import gdown
import os

os.makedirs("models", exist_ok=True)

def download_models(file_id,file_name):
    url = f"https://drive.google.com/uc?id={file_id}"
    gdown.download(url, f"models/{file_name}.pt", fuzzy=True)

download_models("1nF4ZCVpWWHQHOV9_jjVjIvItFQd-oYfP", "product")
download_models("1leM5Epvdpy559g2cel4RBedmT1K0VzFk", "shelves")

