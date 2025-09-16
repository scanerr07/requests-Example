import requests

# Son 30 haberin ID'sini al
url_id = "https://hacker-news.firebaseio.com/v0/newstories.json"
ids = requests.get(url_id).json()[:30]  # Son 30 ID

# Her ID için detayları çek ve terminale yazdır
for id in ids:
    url_data = f"https://hacker-news.firebaseio.com/v0/item/{id}.json"

    try:
        response = requests.get(url_data).json()

        # Eğer response None ise atla
        if not response:
            print(f"Haber ID {id} boş, atlandı.")
            continue

        # İstediğin alanları seç
        title = response.get("title", "Başlık yok")
        link = response.get("url", "Link yok")
        author = response.get("by", "Yazar yok")

        # Terminale yazdır
        print(f"Başlık: {title}")
        print(f"Link: {link}")
        print(f"Yazar: {author}")
        print("-" * 40)  # Ayırıcı çizgi

    except Exception as e:
        print(f"Haber ID {id} alınamadı, hata: {e}")
