"""
Observer Pattern - Event yönetim sistemi.

Faz 3'te uygulanan bu pattern, bildirim olaylarını
dinleyicilere iletir — loosely coupled bir yapıda.

Önceki sorun:
    Bildirim gönderildikten sonra yapılacak işlemler
    (loglama, istatistik, retry) doğrudan bildirim
    koduna gömülüydü. Yeni bir "sonrası işlemi" eklemek
    mevcut kodu değiştirmeyi gerektiriyordu.

Çözüm:
    EventManager, olayları yayınlar (publish).
    Listener'lar olayları dinler (subscribe).
    Yeni listener eklemek mevcut kodu DEĞİŞTİRMEZ.
    → Open/Closed Principle'ın net gösterimi.
"""

from abc import ABC, abstractmethod


class EventListener(ABC):
    """Event dinleyicisi için soyut temel sınıf.
    
    Observer Pattern:
    Her dinleyici bu sınıfı extend eder ve update()
    metodunu kendi ihtiyacına göre uygular.
    """
    
    @abstractmethod
    def update(self, event: str, data: dict) -> None:
        """Event gerçekleştiğinde çağrılır.
        
        Args:
            event: Event adı (örn. "bildirim_gonderildi")
            data: Event ile birlikte gelen veriler
        """
        pass


class EventManager:
    """Event yöneticisi - Observer pattern'in merkezi.
    
    Görevleri:
    - Listener'ları event'lere kaydetmek (subscribe)
    - Listener'ları kaldırmak (unsubscribe)
    - Event gerçekleştiğinde tüm listener'ları bilgilendirmek (notify)
    
    Kullanım:
        manager = EventManager()
        manager.subscribe("bildirim_gonderildi", LogListener())
        manager.subscribe("bildirim_gonderildi", StatisticsListener())
        
        # Bir event olduğunda:
        manager.notify("bildirim_gonderildi", {"recipient": "user@mail.com"})
        # -> Tüm kayıtlı listener'lar bilgilendirilir
    """
    
    def __init__(self):
        self._listeners: dict[str, list[EventListener]] = {}
    
    def subscribe(self, event: str, listener: EventListener) -> None:
        """Bir listener'ı bir event'e kaydeder.
        
        Args:
            event: Dinlenecek event adı
            listener: Kaydedilecek dinleyici
        """
        if event not in self._listeners:
            self._listeners[event] = []
        self._listeners[event].append(listener)
    
    def unsubscribe(self, event: str, listener: EventListener) -> None:
        """Bir listener'ı bir event'ten kaldırır.
        
        Args:
            event: Event adı
            listener: Kaldırılacak dinleyici
        """
        if event in self._listeners:
            self._listeners[event].remove(listener)
    
    def notify(self, event: str, data: dict) -> None:
        """Bir event'i tüm kayıtlı listener'lara bildirir.
        
        Args:
            event: Gerçekleşen event adı
            data: Event verisi
        """
        if event in self._listeners:
            for listener in self._listeners[event]:
                listener.update(event, data)
