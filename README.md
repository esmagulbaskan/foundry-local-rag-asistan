# 🤖 Microsoft Foundry Local RAG Asistanı

Bu proje, internet bağlantısı olmadan tamamen bilgisayar üzerinde (yerel olarak) çalışan ve kullanıcının kendi belgelerinden bilgi çekerek soruları yanıtlayan interaktif bir yapay zeka asistanıdır.

## 📌 Projenin Amacı ve RAG (Retrieval-Augmented Generation) Mantığı
Standart yapay zeka modelleri bilmedikleri konularda halüsinasyon görebilir (bilgi uydurabilir). Bu projede kurulan **RAG pipeline'ı** sayesinde:
1. Kullanıcının belgeleri (`bilgi.txt`) okunur.
2. Bilgiler **SQLite veritabanına** (`veritabani.db`) kaydedilir.
3. Kullanıcı soru sorduğunda, model önce veritabanından en doğru bilgiyi çeker (Retrieve) ve sadece bu bilgiye dayanarak Türkçe cevap üretir (Generate).

## 🛠️ Kullanılan Teknolojiler
* **Python 3.14**
* **Microsoft Foundry Local SDK** (Yerel model yönetimi için)
* **Qwen / Phi Dil Modelleri** (Cihaz üstü LLM çalıştırma)
* **SQLite3** (Metin ve veri depolama)

## 🚀 Nasıl Çalıştırılır?
1. Gerekli kütüphaneleri yükleyin:
   ```bash
   pip install foundry-local-sdk
## 📸 Programın Çalışma Ekranı
<img width="1825" height="325" alt="Ekran görüntüsü 2026-07-20 145044" src="https://github.com/user-attachments/assets/c3334e39-f354-47f5-9a49-fa26ed1d4fd4" />

