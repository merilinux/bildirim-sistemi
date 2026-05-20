"""
Observer Pattern - Somut dinleyiciler.

Her listener, EventListener'ı extend eder ve
kendi tepkisini uygular.

⭐ OCP (Open/Closed Principle) Gösterimi:
Bu dosyaya yeni bir listener eklemek veya tamamen
ayrı bir dosyada yeni listener oluşturmak için
MEVCUT KODU DEĞİŞTİRMEK GEREKMEZ.

Örnek: StatisticsListener ve RetryAlertListener,
EventManager veya diğer listener'ları hiç değiştirmeden
eklenmiştir.
"""

from src.gozlemciler.olay_yoneticisi import EventListener


class LogListener(EventListener):
    """Bildirim olaylarını loglayan dinleyici."""
    
    def __init__(self):
        self.logs: list[str] = []
    
    def update(self, event: str, data: dict) -> None:
        """Event bilgisini loglar."""
        log_entry = (f"[EVENT-LOG] {event}: "
                     f"kanal={data.get('channel')}, "
                     f"alıcı={data.get('recipient')}, "
                     f"başarılı={data.get('success')}")
        print(f"  {log_entry}")
        self.logs.append(log_entry)


class StatisticsListener(EventListener):
    """Bildirim istatistiklerini toplayan dinleyici.
    
    ⭐ OCP Gösterimi:
    Bu sınıf, mevcut kodu hiç değiştirmeden eklendi.
    EventManager'a subscribe edildiğinde otomatik olarak
    istatistik toplamaya başlar.
    """
    
    def __init__(self):
        self.stats = {
            "toplam": 0,
            "basarili": 0,
            "basarisiz": 0,
            "kanal_bazli": {}
        }
    
    def update(self, event: str, data: dict) -> None:
        """İstatistikleri günceller."""
        self.stats["toplam"] += 1
        
        if data.get("success"):
            self.stats["basarili"] += 1
        else:
            self.stats["basarisiz"] += 1
        
        # Kanal bazlı istatistik
        channel = data.get("channel", "unknown")
        if channel not in self.stats["kanal_bazli"]:
            self.stats["kanal_bazli"][channel] = {"basarili": 0, "basarisiz": 0}
        
        if data.get("success"):
            self.stats["kanal_bazli"][channel]["basarili"] += 1
        else:
            self.stats["kanal_bazli"][channel]["basarisiz"] += 1
        
        print(f"  [STATS] Toplam: {self.stats['toplam']}, "
              f"Başarılı: {self.stats['basarili']}, "
              f"Başarısız: {self.stats['basarisiz']}")
    
    def get_report(self) -> str:
        """İstatistik raporu döndürür."""
        lines = ["\n=== İstatistik Raporu ==="]
        lines.append(f"  Toplam gönderim: {self.stats['toplam']}")
        lines.append(f"  Başarılı: {self.stats['basarili']}")
        lines.append(f"  Başarısız: {self.stats['basarisiz']}")
        
        if self.stats['toplam'] > 0:
            oran = (self.stats['basarili'] / self.stats['toplam']) * 100
            lines.append(f"  Başarı oranı: %{oran:.1f}")
        
        lines.append("\n  Kanal Bazlı:")
        for channel, stats in self.stats["kanal_bazli"].items():
            lines.append(f"    {channel}: ✓{stats['basarili']} ✗{stats['basarisiz']}")
        
        return "\n".join(lines)


class RetryAlertListener(EventListener):
    """Başarısız bildirimlerde uyarı veren dinleyici.
    
    ⭐ OCP Gösterimi:
    Bu sınıf da mevcut kodu hiç değiştirmeden eklendi.
    Sadece 'bildirim_basarisiz' event'ine subscribe
    edilerek kullanılır.
    """
    
    def __init__(self):
        self.alerts: list[str] = []
    
    def update(self, event: str, data: dict) -> None:
        """Başarısız bildirimler için uyarı verir."""
        if event == "bildirim_basarisiz":
            alert = (f"⚠️  UYARI: Bildirim gönderilemedi! "
                     f"Kanal: {data.get('channel')}, "
                     f"Alıcı: {data.get('recipient')}, "
                     f"Hata: {data.get('error', 'Bilinmiyor')}")
            print(f"  {alert}")
            self.alerts.append(alert)
