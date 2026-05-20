"""
Observer Pattern testleri.
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.gozlemciler.olay_yoneticisi import EventManager, EventListener
from src.gozlemciler.dinleyiciler import LogListener, StatisticsListener, RetryAlertListener


class MockListener(EventListener):
    """Test için basit dinleyici."""
    def __init__(self):
        self.events = []
    
    def update(self, event: str, data: dict) -> None:
        self.events.append({"event": event, "data": data})


class TestEventManager:
    """EventManager testleri."""
    
    def test_subscribe_and_notify(self):
        """Subscribe edilen listener notify ile bilgilendirilmeli."""
        manager = EventManager()
        listener = MockListener()
        
        manager.subscribe("test_event", listener)
        manager.notify("test_event", {"key": "value"})
        
        assert len(listener.events) == 1
        assert listener.events[0]["event"] == "test_event"
    
    def test_multiple_listeners(self):
        """Aynı event'e birden fazla listener kaydedilebilmeli."""
        manager = EventManager()
        listener1 = MockListener()
        listener2 = MockListener()
        
        manager.subscribe("test", listener1)
        manager.subscribe("test", listener2)
        manager.notify("test", {})
        
        assert len(listener1.events) == 1
        assert len(listener2.events) == 1
    
    def test_unsubscribe(self):
        """Unsubscribe edilen listener artık bilgilendirilmemeli."""
        manager = EventManager()
        listener = MockListener()
        
        manager.subscribe("test", listener)
        manager.unsubscribe("test", listener)
        manager.notify("test", {})
        
        assert len(listener.events) == 0
    
    def test_different_events(self):
        """Farklı event'ler bağımsız çalışmalı."""
        manager = EventManager()
        listener = MockListener()
        
        manager.subscribe("event_a", listener)
        manager.notify("event_b", {})  # Farklı event
        
        assert len(listener.events) == 0


class TestListeners:
    """Somut listener testleri."""
    
    def test_log_listener(self):
        """LogListener event'leri loglamalı."""
        listener = LogListener()
        listener.update("test", {"channel": "email", "recipient": "a@b.com", "success": True})
        assert len(listener.logs) == 1
    
    def test_statistics_listener(self):
        """StatisticsListener istatistik toplamalı."""
        listener = StatisticsListener()
        listener.update("send", {"channel": "email", "success": True})
        listener.update("send", {"channel": "sms", "success": False})
        
        assert listener.stats["toplam"] == 2
        assert listener.stats["basarili"] == 1
        assert listener.stats["basarisiz"] == 1
    
    def test_statistics_channel_breakdown(self):
        """StatisticsListener kanal bazlı istatistik tutmalı."""
        listener = StatisticsListener()
        listener.update("send", {"channel": "email", "success": True})
        listener.update("send", {"channel": "email", "success": True})
        listener.update("send", {"channel": "sms", "success": False})
        
        assert listener.stats["kanal_bazli"]["email"]["basarili"] == 2
        assert listener.stats["kanal_bazli"]["sms"]["basarisiz"] == 1
    
    def test_retry_alert_listener(self):
        """RetryAlertListener başarısız bildirimlerde uyarı vermeli."""
        listener = RetryAlertListener()
        listener.update("bildirim_basarisiz", {
            "channel": "email",
            "recipient": "test@test.com",
            "success": False
        })
        assert len(listener.alerts) == 1
    
    def test_ocp_new_listener_without_modification(self):
        """OCP: Yeni listener mevcut kodu değiştirmeden eklenebilmeli."""
        # Bu test OCP'yi gösterir:
        # CustomListener'ı eklemek için EventManager'ı değiştirmedik
        class CustomListener(EventListener):
            def __init__(self):
                self.count = 0
            def update(self, event, data):
                self.count += 1
        
        manager = EventManager()
        custom = CustomListener()
        manager.subscribe("test", custom)
        manager.notify("test", {})
        
        assert custom.count == 1
