import sqlite3
from foundry_local_sdk import Configuration, FoundryLocalManager

print("--- YEREL RAG ASİSTANI BAŞLATILIYOR ---")
print("1. Veritabanı kontrol ediliyor ve bilgi.txt yükleniyor...")

# 1. VERİTABANI VE BİLGİ KAYDI
conn = sqlite3.connect("veritabani.db")
cursor = conn.cursor()
cursor.execute(
    "CREATE TABLE IF NOT EXISTS belgeler (id INTEGER PRIMARY KEY, metin TEXT)"
)
cursor.execute("DELETE FROM belgeler")

with open("bilgi.txt", "r", encoding="utf-8") as file:
    for satir in file:
        satir = satir.strip()
        if satir:
            cursor.execute("INSERT INTO belgeler (metin) VALUES (?)", (satir,))
conn.commit()

# Veritabanındaki tüm bilgileri hafızaya alalım
cursor.execute("SELECT metin FROM belgeler")
kayitlar = cursor.fetchall()
bulunan_bilgiler = "\n".join([k[0] for k in kayitlar])

# 2. MODELİ YÜKLEME
print("2. Yapay zeka modeli hazırlanıyor...")
config = Configuration(app_name="RAG_Projesi")
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-0.5b")
model.load()
client = model.get_chat_client()

print("\n-----------------------------------------------------------")
print("SİSTEM HAZIR! Artık asistana istediğiniz soruyu sorabilirsiniz.")
print("(Sohbetten çıkmak için 'çıkış' veya 'q' yazıp Enter'a basın)")
print("-----------------------------------------------------------\n")

# 3. CANLI SOHBET DÖNGÜSÜ (Sen 'çıkış' yazana kadar sürekli soru sorabilirsin!)
while True:
    try:
        user_input = input("\nSorunuzu yazın: ")
    except EOFError:
        break

    # Eğer kullanıcı çıkmak isterse döngüyü bitir
    if user_input.lower() in ["çıkış", "cikis", "q", "exit", "quit"]:
        print("\nAsistandan çıkılıyor... Görüşmek üzere!")
        break

    if not user_input.strip():
        continue

    print("Asistan cevaplıyor...\n")
    print("--- YAPAY ZEKANIN CEVABI ---")

    # Modele hem veritabanını hem de senin o an klavyeden yazdığın soruyu veriyoruz
    system_talimati = (
        f"Sen yardımcı bir asistansın. SADECE aşağıdaki bilgileri okuyarak soruyu cevapla. "
        f"Bilgilerin dışına asla çıkma ve kısa, net cevap ver.\n\nVERİTABANINDAKİ BİLGİLER:\n{bulunan_bilgiler}"
    )

    messages = [
        {"role": "system", "content": system_talimati},
        {"role": "user", "content": user_input},
    ]

    for chunk in client.complete_streaming_chat(messages):
        if chunk.choices and len(chunk.choices) > 0:
            content = chunk.choices[0].delta.content
            if content:
                print(content, end="", flush=True)
    print("\n----------------------------")

conn.close()