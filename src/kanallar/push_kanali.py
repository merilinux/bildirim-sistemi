"""
Push bildirim kanalı.

Factory Method (Faz 1) ile oluşturulan kanal implementasyonu.
Template Method (Faz 3) adımlarını push bildirimine özgü şekilde uygular.
"""

from src.kanallar.temel import NotificationChannel
from src.servisler.yapilandirma import Config


class PushChannel(NotificationChannel):
    """Push notification ile bildirim gönderen kanal.
    
    Özellikler:
    - Kullanıcı device token'ı gereklidir
    - Mesaj JSON formatında sarmalanır
    - Push API ayarları Config singleton'dan alınır
    """
    
    def __init__(self):
        self.config = Config()
    
    def validate(self, recipient: str, message: str) -> None:
        """Device token'ın varlığını kontrol eder."""
        if not recipient or not recipient.strip():
            raise ValueError(f"Geçersiz device token: {recipient}")
        if not message or not message.strip():
            raise ValueError("Mesaj boş olamaz")
    
    def format_message(self, message: str) -> str:
        """Mesajı push bildirim formatına dönüştürür."""
        return f'{{"title": "Bildirim", "body": "{message}"}}'
    
    def do_send(self, recipient: str, message: str) -> bool:
        """Push bildirim gönderimini simüle eder."""
        api_url = self.config.get("push_api_url")
        print(f"  [PUSH] Gönderiliyor -> {recipient} (API: {api_url})")
        # Gerçek projede burada Firebase/APNs kullanılırdı
        return True
    
    def get_channel_name(self) -> str:
        return "push"
