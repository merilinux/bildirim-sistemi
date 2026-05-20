"""
Strategy Pattern - Strateji temel sınıfı.

Faz 3'te uygulanan bu pattern, algoritmaları
bağımsız sınıflar olarak tanımlar ve runtime'da
değiştirilebilir kılar.
"""

from abc import ABC, abstractmethod


class RetryStrategy(ABC):
    """Tekrar deneme stratejisi için soyut temel sınıf.
    
    Strategy Pattern:
    Her strateji farklı bir bekleme algoritması uygular.
    Runtime'da strateji değiştirilebilir.
    """
    
    @abstractmethod
    def get_delay(self, attempt: int) -> float:
        """Verilen deneme sayısına göre bekleme süresini hesaplar.
        
        Args:
            attempt: Mevcut deneme numarası (0'dan başlar)
            
        Returns:
            float: Bekleme süresi (saniye)
        """
        pass
