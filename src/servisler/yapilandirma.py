"""
Singleton Pattern - Merkezi konfigürasyon yönetimi.

Faz 1'de uygulanan bu pattern, uygulama ayarlarının
tek bir noktadan yönetilmesini sağlar.

Önceki sorun:
    self.smtp_server = "smtp.gmail.com"  # hardcoded
    self.sms_api_key = "abc123xyz"       # hardcoded
    # Her yerde tekrar eden, değiştirilmesi zor ayarlar

Çözüm:
    Config sınıfı tek bir instance olarak tüm ayarları yönetir.
    Ayarlar merkezi, değiştirmesi kolay, tutarlı.
"""

import json
import os


class Config:
    """Uygulama konfigürasyonunu yöneten Singleton sınıf.
    
    Singleton Pattern:
    Bu sınıftan sadece bir tane instance oluşturulabilir.
    Tüm bileşenler aynı konfigürasyon nesnesini paylaşır.
    
    Kullanım:
        config = Config()
        smtp = config.get("smtp_server")
        config.set("max_retry", 5)
    """
    
    _instance = None
    _initialized = False
    
    def __new__(cls):
        """Singleton: Her zaman aynı instance'ı döndürür."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        """İlk oluşturmada varsayılan ayarları yükler."""
        if not Config._initialized:
            self._settings = {}
            self._load_defaults()
            Config._initialized = True
    
    def _load_defaults(self):
        """Varsayılan konfigürasyon değerlerini yükler."""
        self._settings = {
            # E-posta ayarları
            "smtp_server": "smtp.gmail.com",
            "smtp_port": 587,
            "email_sender": "sistem@firma.com",
            
            # SMS ayarları
            "sms_api_key": "abc123xyz",
            "sms_api_url": "https://api.smsservisi.com/send",
            
            # Push ayarları
            "push_api_key": "push_key_456",
            "push_api_url": "https://api.pushservisi.com/send",
            
            # Genel ayarlar
            "max_retry": 3,
            "retry_delay": 1,
            "log_enabled": True,
        }
    
    def get(self, key: str, default=None):
        """Konfigürasyon değerini döndürür.
        
        Args:
            key: Ayar anahtarı
            default: Anahtar bulunamazsa döndürülecek varsayılan değer
            
        Returns:
            Ayar değeri veya default
        """
        return self._settings.get(key, default)
    
    def set(self, key: str, value):
        """Konfigürasyon değerini günceller.
        
        Args:
            key: Ayar anahtarı
            value: Yeni değer
        """
        self._settings[key] = value
    
    def get_all(self) -> dict:
        """Tüm konfigürasyon değerlerini döndürür."""
        return self._settings.copy()
    
    @classmethod
    def reset(cls):
        """Singleton'ı sıfırlar (test amaçlı)."""
        cls._instance = None
        cls._initialized = False
    
    def __repr__(self):
        return f"Config(settings={len(self._settings)} items)"
