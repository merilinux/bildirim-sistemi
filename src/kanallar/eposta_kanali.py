"""
E-posta bildirim kanalı.

Factory Method (Faz 1) ile oluşturulan kanal implementasyonu.
Template Method (Faz 3) adımlarını e-posta'ya özgü şekilde uygular.
"""

from src.kanallar.temel import NotificationChannel
from src.servisler.yapilandirma import Config


class EmailChannel(NotificationChannel):
    """E-posta ile bildirim gönderen kanal.
    
    Özellikler:
    - Alıcı adresi '@' içermeli
    - Mesaj HTML formatına dönüştürülür
    - SMTP ayarları Config singleton'dan alınır
    """
    
    def __init__(self):
        self.config = Config()
    
    def validate(self, recipient: str, message: str) -> None:
        """E-posta adresinin geçerliliğini kontrol eder."""
        if not recipient or "@" not in recipient:
            raise ValueError(f"Geçersiz e-posta adresi: {recipient}")
        if not message or not message.strip():
            raise ValueError("Mesaj boş olamaz")
    
    def format_message(self, message: str) -> str:
        """Mesajı basit HTML formatına dönüştürür."""
        return f"<html><body><p>{message}</p></body></html>"
    
    def do_send(self, recipient: str, message: str) -> bool:
        """E-posta gönderimini simüle eder."""
        smtp_server = self.config.get("smtp_server")
        smtp_port = self.config.get("smtp_port")
        print(f"  [EMAIL] Gönderiliyor -> {recipient} (SMTP: {smtp_server}:{smtp_port})")
        # Gerçek projede burada smtplib kullanılırdı
        return True
    
    def get_channel_name(self) -> str:
        return "email"
