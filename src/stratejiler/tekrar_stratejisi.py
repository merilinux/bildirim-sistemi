"""
Strategy Pattern - Tekrar deneme stratejileri.

Önceki sorun:
    Retry mantığı her kanal tipinin if bloğuna
    copy-paste edilmişti. Retry davranışını değiştirmek
    = 3 farklı yeri değiştirmek.

Çözüm:
    Her retry stratejisi bağımsız bir sınıf.
    Yeni strateji eklemek = yeni sınıf eklemek.
    Mevcut kod değişmez.
"""

from src.stratejiler.temel import RetryStrategy


class ImmediateRetryStrategy(RetryStrategy):
    """Hemen tekrar dene - bekleme yok.
    
    Kullanım durumu: Geçici ağ sorunları için
    hızlı retry gerektiğinde.
    """
    
    def get_delay(self, attempt: int) -> float:
        """Her zaman 0 döndürür (bekleme yok)."""
        return 0.0


class ExponentialBackoffStrategy(RetryStrategy):
    """Üstel bekleme stratejisi.
    
    Her denemede bekleme süresi 2 katına çıkar.
    Örnek: 1s -> 2s -> 4s -> 8s ...
    
    Kullanım durumu: API rate limiting veya
    sunucu yük dengelemesi gereken durumlarda.
    """
    
    def __init__(self, base_delay: float = 1.0):
        self.base_delay = base_delay
    
    def get_delay(self, attempt: int) -> float:
        """Üstel olarak artan bekleme süresi hesaplar."""
        return self.base_delay * (2 ** attempt)


class FixedIntervalStrategy(RetryStrategy):
    """Sabit aralıklı tekrar deneme stratejisi.
    
    Her denemede aynı süre beklenir.
    Örnek: 2s -> 2s -> 2s ...
    
    Kullanım durumu: Tutarlı bekleme gereken
    basit senaryolarda.
    """
    
    def __init__(self, interval: float = 2.0):
        self.interval = interval
    
    def get_delay(self, attempt: int) -> float:
        """Her zaman sabit süre döndürür."""
        return self.interval
