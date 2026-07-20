import sys
from foundry_local_sdk import Configuration, FoundryLocalManager
from config import APP_NAME, MODEL_NAME

def model_yukle():
    """Microsoft Foundry Local modelini yükler ve client döndürür."""
    try:
        config = Configuration(app_name=APP_NAME)
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance
        model = manager.catalog.get_model(MODEL_NAME)
        model.load()
        return model.get_chat_client()
    except Exception as e:
        print(f"\n[KRİTİK HATA] Yapay zeka modeli yüklenemedi!")
        print(f"Detay: {e}\nLütfen model adını veya kurulumunuzu kontrol edin.")
        sys.exit()