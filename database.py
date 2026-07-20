import sys
import chromadb
from chromadb.utils import embedding_functions
from config import TXT_FILE

# Yazıları matematiksel vektörlere çeviren yerel embedding modeli
sentence_transformer_ef = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

def veritabani_hazirla():
    """bilgi.txt dosyasını paragraflara böler ve ChromaDB Vektör Veritabanına yükler."""
    try:
        # Yerel klasörde çalışan bir vektör veritabanı başlatıyoruz
        client = chromadb.PersistentClient(path="./vektor_db")
        
        # Eski koleksiyon varsa sıfırlıyoruz ki temiz başlasın
        try:
            client.delete_collection("rag_belgeleri")
        except:
            pass

        koleksiyon = client.create_collection(
            name="rag_belgeleri",
            embedding_function=sentence_transformer_ef
        )

        with open(TXT_FILE, "r", encoding="utf-8") as file:
            metin = file.read()
            
        # Metni boş satırlardan paragraflara bölüyoruz (Chunking işlemi)
        paragraflar = [p.strip() for p in metin.split("\n\n") if p.strip()]
        if not paragraflar: # Eğer çift satır yoksa tek satır satır böl
            paragraflar = [p.strip() for p in metin.split("\n") if p.strip()]

        # Paragrafları benzersiz ID'lerle vektör veritabanına ekliyoruz
        id_listesi = [f"id_{i}" for i in range(len(paragraflar))]
        koleksiyon.add(
            documents=paragraflar,
            ids=id_listesi
        )
        print(f"--> Başarılı: {len(paragraflar)} adet paragraf vektörlere dönüştürüldü ve indekslendi.")

    except FileNotFoundError:
        print(f"\n[HATA] '{TXT_FILE}' dosyası bulunamadı!")
        sys.exit()
    except Exception as e:
        print(f"\n[HATA] Vektör veritabanı oluşturulurken sorun çıktı: {e}")
        sys.exit()

def en_alakali_bilgileri_bul(soru, n_sonuc=2):
    """Kullanıcının sorusuyla anlamca EN ÇOK EŞLEŞEN paragrafları bulup getirir (Semantic Search)."""
    client = chromadb.PersistentClient(path="./vektor_db")
    koleksiyon = client.get_collection(
        name="rag_belgeleri",
        embedding_function=sentence_transformer_ef
    )
    
    # Soruya en benzeyen top-N belgeyi getir
    sonuclar = koleksiyon.query(
        query_texts=[soru],
        n_results=n_sonuc
    )
    
    bulunan_paragraflar = sonuclar["documents"][0]
    return "\n---\n".join(bulunan_paragraflar)