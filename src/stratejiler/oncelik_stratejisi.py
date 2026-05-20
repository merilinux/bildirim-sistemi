"""
Strategy Pattern - Önceliklendirme stratejileri.

Bildirim önceliğini belirlemek için farklı stratejiler.
Runtime'da değiştirilebilir.
"""

from abc import ABC, abstractmethod
from typing import List


class PriorityStrategy(ABC):
    """Bildirim önceliklendirme stratejisi.
    
    Strategy Pattern:
    Farklı kriterlere göre öncelik belirleyen
    stratejiler tanımlar.
    """
    
    @abstractmethod
    def determine_priority(self, message: str, recipient: str) -> str:
        """Mesaj ve alıcıya göre öncelik belirler.
        
        Returns:
            str: "dusuk", "normal", "yuksek", veya "kritik"
        """
        pass


class DefaultPriorityStrategy(PriorityStrategy):
    """Varsayılan strateji - her zaman 'normal' öncelik."""
    
    def determine_priority(self, message: str, recipient: str) -> str:
        return "normal"


class KeywordPriorityStrategy(PriorityStrategy):
    """Anahtar kelime bazlı önceliklendirme.
    
    Mesajda belirli kelimeler varsa önceliği yükseltir.
    """
    
    URGENT_KEYWORDS = ["acil", "urgent", "kritik", "önemli", "güvenlik"]
    
    def determine_priority(self, message: str, recipient: str) -> str:
        message_lower = message.lower()
        for keyword in self.URGENT_KEYWORDS:
            if keyword in message_lower:
                return "yuksek"
        return "normal"


class VIPPriorityStrategy(PriorityStrategy):
    """VIP kullanıcı bazlı önceliklendirme.
    
    Belirli alıcılar VIP listesindeyse öncelik yükseltilir.
    """
    
    def __init__(self, vip_list: List[str]):
        self.vip_list = vip_list
    
    def determine_priority(self, message: str, recipient: str) -> str:
        if recipient in self.vip_list:
            return "yuksek"
        return "normal"
