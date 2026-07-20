from database import veritabani_hazirla, en_alakali_bilgileri_bul
from model import model_yukle
from config import SYSTEM_PROMPT_TEMPLATE

def main():
    print("--- YEREL VEKTÖR RAG ASİSTANI BAŞLATILIYOR ---")
    
    print("1. Vektör Veritabanı (ChromaDB) hazırlanıyor ve belgeler indeksleniyor...")
    veritabani_hazirla()
    
    print("2. Yapay zeka modeli hazırlanıyor...")
    client = model_yukle()
    
    print("\n-----------------------------------------------------------")
    print("GERÇEK RAG SİSTEMİ HAZIR! (Semantic Search Aktif)")
    print("(Sohbetten çıkmak için 'çıkış' veya 'q' yazıp Enter'a basın)")
    print("-----------------------------------------------------------\n")

    while True:
        try:
            user_input = input("\nSorunuzu yazın: ")
        except (EOFError, KeyboardInterrupt):
            print("\nProgram zorla kapatıldı. Görüşmek üzere!")
            break

        if user_input.lower() in ["çıkış", "cikis", "q", "exit", "quit"]:
            print("\nAsistandan çıkılıyor... Görüşmek üzere!")
            break

        if not user_input.strip():
            continue

        print("--> Vektör veritabanında en alakalı paragraflar aranıyor (Retrieval)...")
        # 3. AŞAMANIN KALBİ: Sadece sorumuzla alakalı en iyi 2 bilgiyi çekiyoruz!
        alakali_bilgiler = en_alakali_bilgileri_bul(user_input, n_sonuc=2)
        
        print("Asistan cevaplıyor...\n")
        print("--- YAPAY ZEKANIN CEVABI ---")

        system_talimati = SYSTEM_PROMPT_TEMPLATE.format(bilgiler=alakali_bilgiler)

        try:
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
        except Exception as e:
            print(f"\n[HATA] Cevap üretilirken bir sorun oluştu: {e}")

if __name__ == "__main__":
    main()