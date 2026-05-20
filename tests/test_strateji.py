"""
Strategy Pattern testleri.
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.stratejiler.tekrar_stratejisi import (
    ImmediateRetryStrategy,
    ExponentialBackoffStrategy,
    FixedIntervalStrategy
)
from src.stratejiler.oncelik_stratejisi import (
    DefaultPriorityStrategy,
    KeywordPriorityStrategy,
    VIPPriorityStrategy
)


class TestRetryStrategies:
    """Retry stratejileri testleri."""
    
    def test_immediate_retry_no_delay(self):
        """ImmediateRetry her zaman 0 beklemeli."""
        strategy = ImmediateRetryStrategy()
        assert strategy.get_delay(0) == 0.0
        assert strategy.get_delay(5) == 0.0
    
    def test_exponential_backoff(self):
        """ExponentialBackoff üstel artmalı."""
        strategy = ExponentialBackoffStrategy(base_delay=1.0)
        assert strategy.get_delay(0) == 1.0   # 1 * 2^0
        assert strategy.get_delay(1) == 2.0   # 1 * 2^1
        assert strategy.get_delay(2) == 4.0   # 1 * 2^2
        assert strategy.get_delay(3) == 8.0   # 1 * 2^3
    
    def test_exponential_backoff_custom_base(self):
        """Özel base_delay ile çalışmalı."""
        strategy = ExponentialBackoffStrategy(base_delay=0.5)
        assert strategy.get_delay(0) == 0.5
        assert strategy.get_delay(1) == 1.0
        assert strategy.get_delay(2) == 2.0
    
    def test_fixed_interval(self):
        """FixedInterval her zaman aynı süreyi döndürmeli."""
        strategy = FixedIntervalStrategy(interval=3.0)
        assert strategy.get_delay(0) == 3.0
        assert strategy.get_delay(1) == 3.0
        assert strategy.get_delay(10) == 3.0


class TestPriorityStrategies:
    """Önceliklendirme stratejileri testleri."""
    
    def test_default_always_normal(self):
        """DefaultPriority her zaman 'normal' döndürmeli."""
        strategy = DefaultPriorityStrategy()
        assert strategy.determine_priority("herhangi mesaj", "user") == "normal"
    
    def test_keyword_detects_urgent(self):
        """KeywordPriority acil kelimeleri algılamalı."""
        strategy = KeywordPriorityStrategy()
        assert strategy.determine_priority("Acil durum!", "user") == "yuksek"
        assert strategy.determine_priority("Bu kritik bir uyarı", "user") == "yuksek"
        assert strategy.determine_priority("Normal bildirim", "user") == "normal"
    
    def test_keyword_case_insensitive(self):
        """KeywordPriority büyük/küçük harf duyarsız olmalı."""
        strategy = KeywordPriorityStrategy()
        assert strategy.determine_priority("ACİL DURUM", "user") == "yuksek"
    
    def test_vip_priority(self):
        """VIPPriority VIP listesindeki kullanıcıları algılamalı."""
        strategy = VIPPriorityStrategy(vip_list=["ceo@firma.com", "cto@firma.com"])
        assert strategy.determine_priority("Merhaba", "ceo@firma.com") == "yuksek"
        assert strategy.determine_priority("Merhaba", "intern@firma.com") == "normal"
    
    def test_strategies_are_interchangeable(self):
        """Stratejiler runtime'da değiştirilebilmeli."""
        strategies = [
            DefaultPriorityStrategy(),
            KeywordPriorityStrategy(),
            VIPPriorityStrategy(vip_list=[])
        ]
        
        # Hepsi aynı arayüzü uyguluyor
        for strategy in strategies:
            result = strategy.determine_priority("Test", "user@test.com")
            assert result in ["dusuk", "normal", "yuksek", "kritik"]
