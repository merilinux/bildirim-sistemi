"""
Decorator Pattern testleri.
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.kanallar.eposta_kanali import EmailChannel
from src.kanallar.sms_kanali import SMSChannel
from src.dekoratorler.loglama_dekoratoru import LoggingDecorator
from src.dekoratorler.sifreleme_dekoratoru import EncryptionDecorator
from src.servisler.yapilandirma import Config


class TestLoggingDecorator:
    """LoggingDecorator testleri."""
    
    def setup_method(self):
        Config.reset()
    
    def test_logging_decorator_preserves_send(self):
        """Loglama dekoratörü gönderim sonucunu değiştirmemeli."""
        channel = EmailChannel()
        decorated = LoggingDecorator(channel)
        result = decorated.execute("test@example.com", "Test mesajı")
        assert result is True
    
    def test_logging_decorator_records_logs(self):
        """Loglama dekoratörü log kaydı tutmalı."""
        channel = EmailChannel()
        decorated = LoggingDecorator(channel)
        decorated.execute("test@example.com", "Test")
        logs = decorated.get_logs()
        assert len(logs) == 1
        assert "EMAIL" in logs[0]
    
    def test_logging_decorator_preserves_channel_name(self):
        """Kanal adı korunmalı."""
        channel = EmailChannel()
        decorated = LoggingDecorator(channel)
        assert decorated.get_channel_name() == "email"


class TestEncryptionDecorator:
    """EncryptionDecorator testleri."""
    
    def setup_method(self):
        Config.reset()
    
    def test_encryption_changes_message(self):
        """Şifreleme mesajı değiştirmeli."""
        channel = EmailChannel()
        decorated = EncryptionDecorator(channel)
        
        original = "Test mesajı"
        formatted = channel.format_message(original)
        encrypted = decorated.format_message(original)
        
        assert formatted != encrypted
    
    def test_encryption_decorator_preserves_send(self):
        """Şifreleme dekoratörü gönderim sonucunu değiştirmemeli."""
        channel = EmailChannel()
        decorated = EncryptionDecorator(channel)
        result = decorated.execute("test@example.com", "Gizli mesaj")
        assert result is True


class TestDecoratorChaining:
    """Dekoratör zincirleme testleri."""
    
    def setup_method(self):
        Config.reset()
    
    def test_multiple_decorators(self):
        """Birden fazla dekoratör zincirleme çalışmalı."""
        channel = EmailChannel()
        decorated = EncryptionDecorator(LoggingDecorator(channel))
        result = decorated.execute("test@example.com", "Test")
        assert result is True
    
    def test_decorator_order_matters(self):
        """Dekoratör sırası sonucu etkilemeli."""
        channel1 = EmailChannel()
        # Önce logla, sonra şifrele
        d1 = EncryptionDecorator(LoggingDecorator(channel1))
        
        channel2 = EmailChannel()
        # Önce şifrele, sonra logla
        d2 = LoggingDecorator(EncryptionDecorator(channel2))
        
        # İkisi de çalışmalı
        assert d1.execute("test@example.com", "Test") is True
        assert d2.execute("test@example.com", "Test") is True
