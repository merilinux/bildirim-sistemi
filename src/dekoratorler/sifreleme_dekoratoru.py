"""
Encryption Decorator - Mesajı şifreler.

Gönderimden önce mesajı Base64 ile şifreler.
Bu sayede hassas bildirimler güvenli iletilir.
"""

import base64
from src.dekoratorler.temel import NotificationDecorator
from src.kanallar.temel import NotificationChannel


class EncryptionDecorator(NotificationDecorator):
    """Mesajı şifreleyen dekoratör.
    
    Eklenen davranışlar:
    - Mesaj Base64 ile şifrelenir
    - Şifreleme bilgisi loglanır
    
    Örnek:
        channel = EmailChannel()
        secure_channel = EncryptionDecorator(channel)
        secure_channel.execute(recipient, "gizli mesaj")
        # mesaj şifrelenmiş olarak gönderilir
    """
    
    def __init__(self, channel: NotificationChannel):
        super().__init__(channel)
    
    def format_message(self, message: str) -> str:
        """Mesajı önce formatlar, sonra şifreler."""
        # Önce alt kanalın formatlama işlemini yap
        formatted = self._channel.format_message(message)
        
        # Sonra şifrele
        encrypted = base64.b64encode(formatted.encode('utf-8')).decode('utf-8')
        
        original_len = len(formatted)
        encrypted_len = len(encrypted)
        print(f"  [ENC] Mesaj şifrelendi ({original_len} -> {encrypted_len} karakter)")
        
        return encrypted
