"""
Bildirim servisi.

Factory Method ile kanal oluşturma, Singleton ile
konfigürasyon yönetimini birleştiren servis katmanı.
"""

from src.servisler.fabrika import get_factory
from src.servisler.yapilandirma import Config
from src.modeller.bildirim_modeli import Notification, NotificationType


class NotificationService:
    """Bildirim gönderim servisi.
    
    Factory ve Singleton pattern'lerini kullanarak
    bildirim gönderimini yönetir.
    """
    
    def __init__(self):
        self.config = Config()
        self.history = []
    
    def send(self, notification: Notification) -> bool:
        """Bildirim gönderir.
        
        Args:
            notification: Gönderilecek bildirim
            
        Returns:
            bool: Gönderim başarılı ise True
        """
        channel_type = notification.notification_type.value
        factory = get_factory(channel_type)
        channel = factory.create_channel()
        
        try:
            result = channel.execute(notification.recipient, notification.message)
            self.history.append({
                "notification": str(notification),
                "success": result
            })
            return result
        except ValueError as e:
            print(f"  [HATA] Doğrulama hatası: {e}")
            self.history.append({
                "notification": str(notification),
                "success": False,
                "error": str(e)
            })
            return False
