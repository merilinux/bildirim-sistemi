"""
Logging Decorator - Bildirim gönderimini loglar.

Gönderim öncesi ve sonrası loglama yapar.
Bu sayede loglama mantığı kanal kodundan ayrılmıştır.
"""

import time
from src.dekoratorler.temel import NotificationDecorator
from src.kanallar.temel import NotificationChannel


class LoggingDecorator(NotificationDecorator):
    """Bildirim gönderimini loglayan dekoratör.
    
    Eklenen davranışlar:
    - Gönderim başlangıç logu
    - Gönderim sonuç logu (süre dahil)
    - Log geçmişi tutma
    """
    
    def __init__(self, channel: NotificationChannel):
        super().__init__(channel)
        self._logs: list[str] = []
    
    def do_send(self, recipient: str, message: str) -> bool:
        """Gönderim öncesi/sonrası loglama yapar."""
        channel_name = self.get_channel_name()
        start_time = time.time()
        
        print(f"  [LOG] [{channel_name.upper()}] Gönderim başlatılıyor -> {recipient}")
        
        # Asıl gönderimi yap
        result = self._channel.do_send(recipient, message)
        
        # Sonucu logla
        elapsed = time.time() - start_time
        status = "BAŞARILI" if result else "BAŞARISIZ"
        log_entry = (f"[{channel_name.upper()}] {recipient} | "
                     f"{status} | {elapsed:.3f}s")
        
        print(f"  [LOG] {log_entry}")
        self._logs.append(log_entry)
        
        return result
    
    def get_logs(self) -> list[str]:
        """Toplanan logları döndürür."""
        return self._logs.copy()
