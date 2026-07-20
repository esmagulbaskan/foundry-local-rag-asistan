# Proje sabit ayarları ve yapılandırmaları

DB_NAME = "veritabani.db"
TXT_FILE = "bilgi.txt"
APP_NAME = "RAG_Projesi"
MODEL_NAME = "qwen2.5-0.5b"

SYSTEM_PROMPT_TEMPLATE = (
    "Sen yardımcı bir asistansın. SADECE aşağıdaki bilgileri okuyarak soruyu cevapla. "
    "Bilgilerin dışına asla çıkma ve kısa, net cevap ver.\n\n"
    "VERİTABANINDAKİ BİLGİLER:\n{bilgiler}"
)