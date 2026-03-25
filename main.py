import sys
import json
import requests

text = input("Введите надпись для картинки с котом: ")
yd_token = input("Введите токен для яндекс диска: ")

url_cat = f"https://cataas.com/cat/says/{text}?json=true"

response_cat = requests.get(url_cat)
if response_cat.status_code != 200:
    print(f"Ошибка запроса JSON: {response_cat.status_code}")
    sys.exit()

#print(response_cat.json())
image_url_cat = response_cat.json()["url"]

response_cat_image = requests.get(image_url_cat, timeout=100)
response_cat.raise_for_status()
file_size = len(response_cat_image.content)

info = {
    "filename": f"{text}.jpg",
    "file_size_bytes": file_size
}

with open(f"{text}_info.json", "w", encoding="utf-8") as f_json:
    json.dump(info, f_json, indent=4, ensure_ascii=False)
print(f"Статус загрузки картинки: {response_cat_image.status_code}")

with open(f"{text}.jpg", "wb") as file:
    file.write(response_cat_image.content)

image_bytes = response_cat_image.content
disk_path = f"PYQA-128/{text}.png"

url_upload = "https://cloud-api.yandex.net/v1/disk/resources/upload"
headers = {"Authorization": f"OAuth {yd_token}"}
params = {"path": disk_path, "overwrite": "true"}
response_upload_link = requests.get(url_upload, headers=headers, params=params)
upload_url = response_upload_link.json()["href"]
response_upload = requests.put(upload_url, data=image_bytes)

