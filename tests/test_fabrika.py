"""
Factory Method Pattern testleri.
"""

import pytest
import sys
import os

# Proje kök dizinini path'e ekle
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.servisler.fabrika import (
    get_factory,
    EmailChannelFactory,
    SMSChannelFactory,
    PushChannelFactory,
    register_factory,
    NotificationChannelFactory
)
from src.kanallar.eposta_kanali import EmailChannel
from src.kanallar.sms_kanali import SMSChannel
from src.kanallar.push_kanali import PushChannel
from src.kanallar.temel import NotificationChannel
from src.servisler.yapilandirma import Config


class TestFactory:
    """Factory Method pattern testleri."""
    
    def setup_method(self):
        """Her test öncesi Config'i sıfırla."""
        Config.reset()
    
    def test_email_factory_creates_email_channel(self):
        """EmailChannelFactory, EmailChannel oluşturmalı."""
        factory = EmailChannelFactory()
        channel = factory.create_channel()
        assert isinstance(channel, EmailChannel)
        assert channel.get_channel_name() == "email"
    
    def test_sms_factory_creates_sms_channel(self):
        """SMSChannelFactory, SMSChannel oluşturmalı."""
        factory = SMSChannelFactory()
        channel = factory.create_channel()
        assert isinstance(channel, SMSChannel)
        assert channel.get_channel_name() == "sms"
    
    def test_push_factory_creates_push_channel(self):
        """PushChannelFactory, PushChannel oluşturmalı."""
        factory = PushChannelFactory()
        channel = factory.create_channel()
        assert isinstance(channel, PushChannel)
        assert channel.get_channel_name() == "push"
    
    def test_get_factory_returns_correct_factory(self):
        """get_factory() doğru factory tipini döndürmeli."""
        email_factory = get_factory("email")
        assert isinstance(email_factory, EmailChannelFactory)
        
        sms_factory = get_factory("sms")
        assert isinstance(sms_factory, SMSChannelFactory)
    
    def test_get_factory_raises_for_unknown_type(self):
        """Bilinmeyen tip için ValueError fırlatmalı."""
        with pytest.raises(ValueError, match="Bilinmeyen kanal tipi"):
            get_factory("whatsapp")
    
    def test_register_new_factory(self):
        """Yeni factory kaydedilebilmeli (OCP)."""
        class MockChannel(NotificationChannel):
            def validate(self, r, m): pass
            def format_message(self, m): return m
            def do_send(self, r, m): return True
            def get_channel_name(self): return "mock"
        
        class MockFactory(NotificationChannelFactory):
            def create_channel(self):
                return MockChannel()
        
        register_factory("mock", MockFactory)
        factory = get_factory("mock")
        channel = factory.create_channel()
        assert channel.get_channel_name() == "mock"
    
    def test_factory_creates_independent_instances(self):
        """Her factory çağrısı yeni instance oluşturmalı."""
        factory = EmailChannelFactory()
        channel1 = factory.create_channel()
        channel2 = factory.create_channel()
        assert channel1 is not channel2


class TestSingleton:
    """Singleton pattern testleri."""
    
    def setup_method(self):
        Config.reset()
    
    def test_singleton_same_instance(self):
        """İki Config nesnesi aynı instance olmalı."""
        config1 = Config()
        config2 = Config()
        assert config1 is config2
    
    def test_singleton_shared_state(self):
        """Bir instance'da yapılan değişiklik diğerinde de görülmeli."""
        config1 = Config()
        config2 = Config()
        config1.set("test_key", "test_value")
        assert config2.get("test_key") == "test_value"
    
    def test_config_defaults_loaded(self):
        """Varsayılan ayarlar yüklenmiş olmalı."""
        config = Config()
        assert config.get("smtp_server") is not None
        assert config.get("sms_api_key") is not None
    
    def test_config_get_with_default(self):
        """Olmayan anahtar için default değer dönmeli."""
        config = Config()
        assert config.get("nonexistent", "default") == "default"
    
    def test_config_reset(self):
        """Reset sonrası yeni instance oluşturulabilmeli."""
        config1 = Config()
        config1.set("custom", "value")
        
        Config.reset()
        config2 = Config()
        assert config2.get("custom") is None
