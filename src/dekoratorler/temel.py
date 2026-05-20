"""
Decorator Pattern - Temel dekoratör sınıfı.

Faz 2'de uygulanan bu pattern, bildirim kanallarına
yeni özellikler eklemeyi mümkün kılar — mevcut kodu
değiştirmeden.

Önceki sorun:
    Loglama, şifreleme gibi özellikler bildirim_gonder()
    metodunun içine gömülüydü. Yeni özellik eklemek =
    mevcut kodu değiştirmek.

Çözüm:
    Decorator pattern ile her özellik bağımsız bir
    sarmalayıcı (wrapper) sınıf olarak eklenir.
    İstenilen özellikler zincirleme bağlanabilir.
"""

from src.kanallar.temel import NotificationChannel


class NotificationDecorator(NotificationChannel):
    """Bildirim kanalı dekoratörü için temel sınıf.
    
    Decorator Pattern:
    Bu sınıf bir NotificationChannel'ı sarmalar ve
    aynı arayüzü sunar. Alt sınıflar istedikleri
    metodları override ederek ek davranış ekler.
    
    Örnek kullanım:
        channel = EmailChannel()
        channel = LoggingDecorator(channel)      # loglama ekle
        channel = EncryptionDecorator(channel)   # şifreleme ekle
        channel.execute(recipient, message)       # tüm özelliklerle gönder
    """
    
    def __init__(self, channel: NotificationChannel):
        """Dekoratörü bir kanal ile başlatır.
        
        Args:
            channel: Sarmalanacak bildirim kanalı
        """
        self._channel = channel
    
    def validate(self, recipient: str, message: str) -> None:
        """Doğrulamayı sarmalanan kanala devreder."""
        return self._channel.validate(recipient, message)
    
    def format_message(self, message: str) -> str:
        """Biçimlendirmeyi sarmalanan kanala devreder."""
        return self._channel.format_message(message)
    
    def do_send(self, recipient: str, message: str) -> bool:
        """Gönderimi sarmalanan kanala devreder."""
        return self._channel.do_send(recipient, message)
    
    def get_channel_name(self) -> str:
        """Kanal adını sarmalanan kanaldan alır."""
        return self._channel.get_channel_name()
