"""
Factory Method Pattern - Bildirim kanalı oluşturma.

Faz 1'de uygulanan bu pattern, bildirim kanallarının
oluşturulma sorumluluğunu merkezi bir yapıya taşır.

Önceki sorun:
    if tip == "email":
        # email gönder
    elif tip == "sms":
        # sms gönder
    ...

Çözüm:
    Her kanal tipi için ayrı bir Factory sınıfı.
    Yeni kanal eklemek = yeni Factory eklemek.
    Mevcut kod değişmez (Open/Closed Principle).
"""

from abc import ABC, abstractmethod
from src.kanallar.temel import NotificationChannel
from src.kanallar.eposta_kanali import EmailChannel
from src.kanallar.sms_kanali import SMSChannel
from src.kanallar.push_kanali import PushChannel


class NotificationChannelFactory(ABC):
    """Bildirim kanalı oluşturmak için soyut factory sınıfı.
    
    Factory Method Pattern:
    Her alt sınıf, create_channel() metodunu kendi kanal
    tipine göre uygular.
    """
    
    @abstractmethod
    def create_channel(self) -> NotificationChannel:
        """Bildirim kanalı oluşturur.
        
        Returns:
            NotificationChannel: Oluşturulan kanal nesnesi
        """
        pass


class EmailChannelFactory(NotificationChannelFactory):
    """E-posta kanalı oluşturan factory."""
    
    def create_channel(self) -> NotificationChannel:
        return EmailChannel()


class SMSChannelFactory(NotificationChannelFactory):
    """SMS kanalı oluşturan factory."""
    
    def create_channel(self) -> NotificationChannel:
        return SMSChannel()


class PushChannelFactory(NotificationChannelFactory):
    """Push bildirim kanalı oluşturan factory."""
    
    def create_channel(self) -> NotificationChannel:
        return PushChannel()


# Factory registry - yeni kanal eklemek için sadece buraya ekleme yapılır
_FACTORY_REGISTRY: dict[str, type[NotificationChannelFactory]] = {
    "email": EmailChannelFactory,
    "sms": SMSChannelFactory,
    "push": PushChannelFactory,
}


def get_factory(channel_type: str) -> NotificationChannelFactory:
    """Kanal tipine göre uygun factory'yi döndürür.
    
    Args:
        channel_type: Kanal tipi ("email", "sms", "push")
        
    Returns:
        NotificationChannelFactory: İlgili factory nesnesi
        
    Raises:
        ValueError: Bilinmeyen kanal tipi
    """
    factory_class = _FACTORY_REGISTRY.get(channel_type)
    if not factory_class:
        available = ", ".join(_FACTORY_REGISTRY.keys())
        raise ValueError(
            f"Bilinmeyen kanal tipi: '{channel_type}'. "
            f"Desteklenen tipler: {available}"
        )
    return factory_class()


def register_factory(channel_type: str, factory_class: type[NotificationChannelFactory]):
    """Yeni bir factory kaydeder.
    
    Bu fonksiyon Open/Closed Principle'ı destekler:
    Mevcut kodu değiştirmeden yeni kanal tipleri eklenebilir.
    """
    _FACTORY_REGISTRY[channel_type] = factory_class
