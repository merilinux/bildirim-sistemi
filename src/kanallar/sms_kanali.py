"""
SMS bildirim kanalı.

Factory Method (Faz 1) ile oluşturulan kanal implementasyonu.
Template Method (Faz 3) adımlarını SMS'e özgü şekilde uygular.
"""

from src.kanallar.temel import NotificationChannel
from src.servisler.yapilandirma import Config


class SMSChannel(NotificationChannel):
    """SMS ile bildirim gönderen kanal.
    
    Özellikler:
    - Telefon numarası '+' ile başlamalı
    - Mesaj 160 karakterle sınırlıdır
    - SMS API ayarları Config singleton'dan alınır
    """
    
    MAX_LENGTH = 160
    
    def __init__(self):
        self.config = Config()
    
    def validate(self, recipient: str, message: str) -> None:
        """Telefon numarasının geçerliliğini kontrol eder."""
        if not recipient or not recipient.startswith("+"):
            raise ValueError(f"Geçersiz telefon numarası: {recipient}")
        if not message or not message.strip():
            raise ValueError("Mesaj boş olamaz")
    
    def format_message(self, message: str) -> str:
        """Mesajı SMS uzunluk sınırına göre kısaltır."""
        if len(message) > self.MAX_LENGTH:
            return message[:self.MAX_LENGTH - 3] + "..."
        return message
    
    def do_send(self, recipient: str, message: str) -> bool:
        """SMS gönderimini simüle eder."""
        api_url = self.config.get("sms_api_url")
        print(f"  [SMS] Gönderiliyor -> {recipient} (API: {api_url})")
        # Gerçek projede burada requests kullanılırdı
        return True
    
    def get_channel_name(self) -> str:
        return "sms"
