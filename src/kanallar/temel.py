"""
Bildirim kanalı temel sınıfı.

Bu modül, tüm bildirim kanallarının uygulaması gereken
arayüzü tanımlar. Template Method pattern (Faz 3) ile
gönderim iş akışının iskeleti burada belirlenir.
"""

from abc import ABC, abstractmethod


class NotificationChannel(ABC):
    """Tüm bildirim kanalları için soyut temel sınıf.
    
    Template Method Pattern (Faz 3):
    execute() metodu, bildirim gönderim sürecinin adımlarını tanımlar.
    Alt sınıflar validate(), format_message() ve do_send() metodlarını
    kendi ihtiyaçlarına göre uygular.
    
    Bu yapı sayesinde:
    - Gönderim akışı tutarlıdır (validate -> format -> send)
    - Her kanal kendi doğrulama ve formatlama kurallarını uygular
    - Yeni kanal eklemek mevcut kodu değiştirmez
    """
    
    def execute(self, recipient: str, message: str) -> bool:
        """Template Method: Bildirim gönderim sürecini yönetir.
        
        Bu metod gönderim iş akışının iskeletini tanımlar.
        Alt sınıflar adımları override eder, ama akışı değiştiremez.
        
        Adımlar:
        1. validate: Alıcı ve mesaj doğrulaması
        2. format_message: Mesajı kanala uygun formata çevir
        3. do_send: Gerçek gönderim işlemi
        
        Args:
            recipient: Alıcı bilgisi (email, telefon, device token)
            message: Gönderilecek mesaj
            
        Returns:
            bool: Gönderim başarılı ise True
        """
        self.validate(recipient, message)
        formatted_message = self.format_message(message)
        return self.do_send(recipient, formatted_message)
    
    @abstractmethod
    def validate(self, recipient: str, message: str) -> None:
        """Alıcı ve mesaj bilgilerini doğrular.
        
        Raises:
            ValueError: Geçersiz alıcı veya mesaj durumunda
        """
        pass
    
    @abstractmethod
    def format_message(self, message: str) -> str:
        """Mesajı bu kanala uygun formata dönüştürür."""
        pass
    
    @abstractmethod
    def do_send(self, recipient: str, message: str) -> bool:
        """Gerçek gönderim işlemini yapar.
        
        Returns:
            bool: Gönderim başarılı ise True
        """
        pass
    
    @abstractmethod
    def get_channel_name(self) -> str:
        """Kanal adını döndürür."""
        pass
