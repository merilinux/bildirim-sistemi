"""
Bildirim Sistemi - Ana Demo Uygulaması

Bu dosya, projede uygulanan tüm tasarım örüntülerinin
nasıl birlikte çalıştığını gösterir.

Kullanılan Pattern'ler:
- Factory Method: Kanal oluşturma
- Singleton: Konfigürasyon yönetimi  
- Decorator: Loglama ve şifreleme
- Facade: Basitleştirilmiş arayüz
- Observer: Event yönetimi
- Strategy: Retry ve önceliklendirme
- Template Method: Gönderim iş akışı
"""

from src.servisler.fabrika import get_factory
from src.servisler.yapilandirma import Config
from src.dekoratorler.loglama_dekoratoru import LoggingDecorator
from src.dekoratorler.sifreleme_dekoratoru import EncryptionDecorator
from src.cephe.bildirim_cephesi import NotificationFacade
from src.gozlemciler.dinleyiciler import LogListener, StatisticsListener, RetryAlertListener
from src.stratejiler.tekrar_stratejisi import (
    ExponentialBackoffStrategy,
    FixedIntervalStrategy
)
from src.stratejiler.oncelik_stratejisi import KeywordPriorityStrategy, VIPPriorityStrategy


def demo_factory_pattern():
    """Faz 1: Factory Method Pattern gösterimi."""
    print("\n" + "=" * 60)
    print("FAZ 1: FACTORY METHOD PATTERN")
    print("=" * 60)
    
    # Factory ile kanal oluşturma - if-else yerine
    for channel_type in ["email", "sms", "push"]:
        factory = get_factory(channel_type)
        channel = factory.create_channel()
        print(f"\n  Kanal oluşturuldu: {channel.get_channel_name()}")
        
        recipient = {
            "email": "test@example.com",
            "sms": "+905551234567",
            "push": "device_123"
        }[channel_type]
        channel.execute(recipient, "Factory test mesajı")


def demo_singleton_pattern():
    """Faz 1: Singleton Pattern gösterimi."""
    print("\n" + "=" * 60)
    print("FAZ 1: SINGLETON PATTERN")
    print("=" * 60)
    
    # İki farklı yerde Config oluştur - aynı nesne
    config1 = Config()
    config2 = Config()
    
    print(f"\n  config1 is config2: {config1 is config2}")  # True
    print(f"  SMTP Server: {config1.get('smtp_server')}")
    
    # Bir yerde değiştir, her yerde değişir
    config1.set("smtp_server", "yeni.smtp.com")
    print(f"  config2'den SMTP: {config2.get('smtp_server')}")  # yeni.smtp.com
    
    # Sıfırla (demo için)
    Config.reset()


def demo_decorator_pattern():
    """Faz 2: Decorator Pattern gösterimi."""
    print("\n" + "=" * 60)
    print("FAZ 2: DECORATOR PATTERN")
    print("=" * 60)
    
    # 1. Normal kanal
    factory = get_factory("email")
    channel = factory.create_channel()
    print("\n  --- Normal gönderim ---")
    channel.execute("user@example.com", "Normal mesaj")
    
    # 2. Loglama eklenmiş kanal
    channel = factory.create_channel()
    logged_channel = LoggingDecorator(channel)
    print("\n  --- Loglamalı gönderim ---")
    logged_channel.execute("user@example.com", "Loglanacak mesaj")
    
    # 3. Hem loglama hem şifreleme
    channel = factory.create_channel()
    secure_channel = EncryptionDecorator(LoggingDecorator(channel))
    print("\n  --- Şifrelemeli + Loglamalı gönderim ---")
    secure_channel.execute("user@example.com", "Gizli mesaj")


def demo_facade_pattern():
    """Faz 2: Facade Pattern gösterimi."""
    print("\n" + "=" * 60)
    print("FAZ 2: FACADE PATTERN")
    print("=" * 60)
    
    facade = NotificationFacade()
    
    # Tek satırda bildirim gönderimi
    print("\n  --- Basit kullanım (Facade) ---")
    facade.send("email", "user@example.com", "Facade ile gönderim!")
    facade.send("sms", "+905551234567", "SMS bildirimi")
    facade.send("push", "device_abc", "Push bildirimi", encrypt=True)


def demo_observer_pattern():
    """Faz 3: Observer Pattern gösterimi."""
    print("\n" + "=" * 60)
    print("FAZ 3: OBSERVER PATTERN")
    print("=" * 60)
    
    facade = NotificationFacade()
    
    # Listener'ları kaydet
    log_listener = LogListener()
    stats_listener = StatisticsListener()
    retry_listener = RetryAlertListener()
    
    facade.subscribe("bildirim_gonderildi", log_listener)
    facade.subscribe("bildirim_gonderildi", stats_listener)
    facade.subscribe("bildirim_basarisiz", stats_listener)
    facade.subscribe("bildirim_basarisiz", retry_listener)
    
    # Bildirimler gönder - listener'lar otomatik bilgilendirilir
    print("\n  --- Observer'lı gönderim ---")
    facade.send("email", "ahmet@example.com", "Observer test 1")
    facade.send("sms", "+905551234567", "Observer test 2")
    facade.send("push", "device_123", "Observer test 3")
    
    # İstatistik raporu
    print(stats_listener.get_report())
    
    # ⭐ OCP Gösterimi: Yeni listener eklemek için mevcut kodu değiştirmedik!
    print("\n  ⭐ OCP: StatisticsListener ve RetryAlertListener,")
    print("  mevcut kodu hiç değiştirmeden eklendi.")


def demo_strategy_pattern():
    """Faz 3: Strategy Pattern gösterimi."""
    print("\n" + "=" * 60)
    print("FAZ 3: STRATEGY PATTERN")
    print("=" * 60)
    
    facade = NotificationFacade()
    
    # 1. Üstel bekleme stratejisi
    print("\n  --- Exponential Backoff Stratejisi ---")
    exp_strategy = ExponentialBackoffStrategy(base_delay=0.1)
    print(f"  Deneme 0: {exp_strategy.get_delay(0):.1f}s")
    print(f"  Deneme 1: {exp_strategy.get_delay(1):.1f}s")
    print(f"  Deneme 2: {exp_strategy.get_delay(2):.1f}s")
    
    # 2. Sabit aralık stratejisi
    print("\n  --- Fixed Interval Stratejisi ---")
    fixed_strategy = FixedIntervalStrategy(interval=0.5)
    print(f"  Deneme 0: {fixed_strategy.get_delay(0):.1f}s")
    print(f"  Deneme 1: {fixed_strategy.get_delay(1):.1f}s")
    print(f"  Deneme 2: {fixed_strategy.get_delay(2):.1f}s")
    
    # 3. Runtime'da strateji değiştirme
    print("\n  --- Runtime strateji değişimi ---")
    facade.set_retry_strategy(ExponentialBackoffStrategy(base_delay=0.1))
    facade.send("email", "user@example.com", "Exponential retry ile gönderim")
    
    # 4. Önceliklendirme stratejisi
    print("\n  --- Önceliklendirme Stratejileri ---")
    keyword_strategy = KeywordPriorityStrategy()
    print(f"  'Normal mesaj' -> {keyword_strategy.determine_priority('Normal mesaj', 'user')}")
    print(f"  'Acil durum!' -> {keyword_strategy.determine_priority('Acil durum!', 'user')}")
    
    vip_strategy = VIPPriorityStrategy(vip_list=["ceo@firma.com"])
    print(f"  'user@mail.com' -> {vip_strategy.determine_priority('Merhaba', 'user@mail.com')}")
    print(f"  'ceo@firma.com' -> {vip_strategy.determine_priority('Merhaba', 'ceo@firma.com')}")


def demo_template_method():
    """Faz 3: Template Method Pattern gösterimi."""
    print("\n" + "=" * 60)
    print("FAZ 3: TEMPLATE METHOD PATTERN")
    print("=" * 60)
    
    # Her kanal aynı execute() akışını takip eder:
    # validate -> format_message -> do_send
    # Ama her biri kendi adımlarını farklı uygular
    
    channels = {
        "email": ("user@example.com", "Template method test"),
        "sms": ("+905551234567", "SMS template test"),
        "push": ("device_token", "Push template test"),
    }
    
    for channel_type, (recipient, message) in channels.items():
        factory = get_factory(channel_type)
        channel = factory.create_channel()
        print(f"\n  --- {channel_type.upper()} kanalı ---")
        print(f"  Adımlar: validate() -> format_message() -> do_send()")
        result = channel.execute(recipient, message)
        print(f"  Sonuç: {'✓ Başarılı' if result else '✗ Başarısız'}")


def main():
    """Tüm pattern demo'larını çalıştırır."""
    print("\n" + "*" * 60)
    print("BİLDİRİM SİSTEMİ - TASARIM ÖRÜNTÜLERİ DEMO")
    print("*" * 60)
    
    # Faz 1: Creational Patterns
    demo_factory_pattern()
    demo_singleton_pattern()
    
    # Faz 2: Structural Patterns
    demo_decorator_pattern()
    demo_facade_pattern()
    
    # Faz 3: Behavioral Patterns
    demo_observer_pattern()
    demo_strategy_pattern()
    demo_template_method()
    
    print("\n" + "*" * 60)
    print("TÜM DEMO'LAR TAMAMLANDI")
    print("*" * 60)


if __name__ == "__main__":
    main()
