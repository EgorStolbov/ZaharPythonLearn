from concurrent.futures import ThreadPoolExecutor
import urllib.request

images = [
    "https://img.magnific.com/free-photo/closeup-scarlet-macaw-from-side-view-scarlet-macaw-closeup-head_488145-3540.jpg?semt=ais_hybrid&w=740&q=80",
    "https://img.magnific.com/free-photo/closeup-shot-beautiful-butterfly-with-interesting-textures-orange-petaled-flower_181624-7640.jpg?semt=ais_hybrid&w=740&q=80",
    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQGyzOGSXCQ8JQMXp1GhgRG3qKSy3nD6VtxYX4VmWMGSXRxBlriQXdHllN5&s=10"
]

def download_file(name, url):
    print(f"Начинаем скачивать: {name}...")
    try:
        urllib.request.urlretrieve(url, name)
    except Exception as e:
        print(f"Произошла ошибка: {e}")
    print(f"Готово! Файл скачан: {name}")

def main():
    with ThreadPoolExecutor(max_workers=3) as executor:
        for i, url in enumerate(images):
            executor.submit(download_file, f"{i}.png", url)

    print(f"Все файлы скачаны!")

if __name__ == "__main__":
    main()
