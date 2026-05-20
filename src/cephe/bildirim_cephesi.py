"""
Facade Pattern - Bildirim sisteminin basitleştirilmiş arayüzü.

Faz 2'de uygulanan bu pattern, karmaşık alt sistemleri
(factory, decorator, config) basit bir arayüz arkasına gizler.

Önceki sorun:
    Kullanıcı kodunun factory, channel, decorator, config
    gibi detayları bilmesi ve yönetmesi gerekiyordu.

Çözüm:
    NotificationFacade tek bir send() metodu ile
    tüm karmaşıklığı gizler.
"""

import time
from src.servisler.fabrika import get_factory
from src.servisler.yapilandirma import Config
from src.dekoratorler.loglama_dekoratoru import LoggingDecorator
from src.dekoratorler.sifreleme_dekoratoru import EncryptionDecorator
from src.gozlemciler.olay_yoneticisi import EventManager
from src.stratejiler.tekrar_stratejisi import RetryStrategy, ImmediateRetryStrategy


class NotificationFacade:
    """Bildirim sisteminin basitleştirilmiş arayüzü.
    
    Facade Pattern:
    Factory, Decorator, Observer, Strategy pattern'lerini
    tek bir kolay-kullanılır arayüz arkasında birleştirir.
    
    Kullanım:
        facade = NotificationFacade()
        facade.send("email", "user@example.com", "Merhaba!")
        facade.send("sms", "+905551234567", "Bildirim", encrypt=True)
    """
    
    def __init__(self):
        self.config = Config()
        self.event_manager = EventManager()
        self._default_retry_strategy: RetryStrategy = ImmediateRetryStrategy()
        self._history: list[dict] = []
    
    def send(self, channel_type: str, recipient: str, message: str,
             encrypt: bool = False,
             retry_strategy: RetryStrategy = None) -> bool:
        """Bildirim gönderir — tüm karmaşıklık burada gizlidir.
        
        Bu metod sırayla şunları yapar:
        1. Factory ile uygun kanalı oluşturur
        2. Decorator ile loglama (ve opsiyonel şifreleme) ekler
        3. Strategy ile retry mekanizmasını uygular
        4. Observer ile sonucu dinleyicilere bildirir
        
        Args:
            channel_type: Kanal tipi ("email", "sms", "push")
            recipient: Alıcı bilgisi
            message: Gönderilecek mesaj
            encrypt: True ise mesaj şifrelenir
            retry_strategy: Özel retry stratejisi (None ise varsayılan kullanılır)
            
        Returns:
            bool: Gönderim başarılı ise True
        """
        # 1. Factory ile kanal oluştur
        factory = get_factory(channel_type)
        channel = factory.create_channel()
        
        # 2. Decorator'ları uygula
        channel = LoggingDecorator(channel)
        if encrypt:
            channel = EncryptionDecorator(channel)
        
        # 3. Retry stratejisini belirle
        strategy = retry_strategy or self._default_retry_strategy
        max_retries = self.config.get("max_retry", 3)
        
        # 4. Retry mekanizması ile gönder
        last_error = None
        for attempt in range(max_retries):
            try:
                result = channel.execute(recipient, message)
                if result:
                    # Başarılı - Observer'lara bildir
                    self.event_manager.notify("bildirim_gonderildi", {
                        "channel": channel_type,
                        "recipient": recipient,
                        "success": True,
                        "attempt": attempt + 1
                    })
                    self._history.append({
                        "channel": channel_type,
                        "recipient": recipient,
                        "success": True
                    })
                    return True
                
                # Başarısız - retry
                delay = strategy.get_delay(attempt)
                if delay > 0:
                    print(f"  [RETRY] Deneme {attempt + 1} başarısız, "
                          f"{delay:.1f}s bekleniyor...")
                    time.sleep(delay)
                    
            except Exception as e:
                last_error = e
                delay = strategy.get_delay(attempt)
                print(f"  [ERROR] Deneme {attempt + 1}: {e}")
                if delay > 0:
                    time.sleep(delay)
        
        # Tüm denemeler başarısız
        self.event_manager.notify("bildirim_basarisiz", {
            "channel": channel_type,
            "recipient": recipient,
            "success": False,
            "error": str(last_error) if last_error else "Max retry exceeded"
        })
        self._history.append({
            "channel": channel_type,
            "recipient": recipient,
            "success": False
        })
        return False
    
    def subscribe(self, event: str, listener):
        """Event dinleyicisi ekler.
        
        Args:
            event: Event adı ("bildirim_gonderildi", "bildirim_basarisiz")
            listener: EventListener implementasyonu
        """
        self.event_manager.subscribe(event, listener)
    
    def set_retry_strategy(self, strategy: RetryStrategy):
        """Varsayılan retry stratejisini değiştirir.
        
        Strategy Pattern: Runtime'da strateji değişimi.
        """
        self._default_retry_strategy = strategy
    
    def get_history(self) -> list[dict]:
        """Gönderim geçmişini döndürür."""
        return self._history.copy()
    
    def get_statistics(self) -> dict:
        """Gönderim istatistiklerini döndürür."""
        total = len(self._history)
        success = sum(1 for h in self._history if h["success"])
        return {
            "toplam": total,
            "basarili": success,
            "basarisiz": total - success,
            "basari_orani": f"%{(success/total*100):.1f}" if total > 0 else "%0"
        }
