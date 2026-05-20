# Tasarım Örüntüleri Belgelendirmesi

Bu dosya, projede uygulanan tüm tasarım örüntülerini belgeler.

---

## Faz 1 — Creational (Yaratımsal) Örüntüler

### 1. Factory Method Pattern

**Nerede:** `src/services/factory.py`

**Sorun:** Bildirim kanalları (email, SMS, push) `bildirim_gonder()` içinde if-else zinciri ile oluşturuluyordu. Yeni kanal eklemek mevcut metodu değiştirmeyi gerektiriyordu.

**Çözüm:** Her kanal tipi için ayrı bir Factory sınıfı oluşturuldu:
- `EmailChannelFactory` → `EmailChannel` oluşturur
- `SMSChannelFactory` → `SMSChannel` oluşturur  
- `PushChannelFactory` → `PushChannel` oluşturur

**Kazanım:** 
- Yeni kanal eklemek = yeni Factory sınıfı eklemek (mevcut kod değişmez)
- `register_factory()` ile runtime'da bile yeni kanal kaydedilebilir
- Her kanal bağımsız test edilebilir

**Önce/Sonra:**

```python
# ❌ ÖNCE (Faz 0)
if tip == "email":
    # email gönderim kodu (50 satır)
elif tip == "sms":
    # sms gönderim kodu (50 satır)
elif tip == "push":
    # push gönderim kodu (50 satır)

# ✅ SONRA (Faz 1)
factory = get_factory("email")  # Doğru factory'yi al
channel = factory.create_channel()  # Kanal oluştur
channel.execute(recipient, message)  # Gönder
```

**UML Diyagramı:** Bkz. `docs/diagrams/phase1_uml.md`

---

### 2. Singleton Pattern

**Nerede:** `src/services/config.py`

**Sorun:** SMTP sunucusu, API anahtarları gibi ayarlar `BildirimYoneticisi.__init__()` içinde hardcoded idi. Birden fazla yerde farklı ayar kullanılma riski vardı.

**Çözüm:** `Config` sınıfı Singleton olarak tasarlandı. `__new__()` override edilerek her zaman aynı instance döndürülür.

**Kazanım:**
- Tüm bileşenler aynı konfigürasyon nesnesini paylaşır
- Ayarlar tek noktadan yönetilir
- Test sırasında `Config.reset()` ile temiz başlangıç yapılabilir

**Önce/Sonra:**

```python
# ❌ ÖNCE (Faz 0)
self.smtp_server = "smtp.gmail.com"  # Hardcoded
self.sms_api_key = "abc123xyz"       # Her yerde tekrar

# ✅ SONRA (Faz 1)
config = Config()  # Her zaman aynı nesne
smtp = config.get("smtp_server")
api_key = config.get("sms_api_key")
```

---

## Faz 2 — Structural (Yapısal) Örüntüler

### 3. Decorator Pattern

**Nerede:** `src/decorators/`

**Sorun:** Loglama ve şifreleme mantığı `bildirim_gonder()` metodunun içine gömülüydü. Yeni bir özellik (loglama, şifreleme, rate limiting vb.) eklemek mevcut kodu değiştirmeyi gerektiriyordu.

**Çözüm:** `NotificationDecorator` temel sınıfı, `NotificationChannel` arayüzünü uygular ve bir kanalı "sarmalar". Alt dekoratörler:
- `LoggingDecorator`: Gönderim süresini ve sonucunu loglar
- `EncryptionDecorator`: Mesajı Base64 ile şifreler

**Kazanım:**
- Özellikler zincirleme eklenebilir: `EncryptionDecorator(LoggingDecorator(channel))`
- Mevcut kanal kodu değişmez
- İstenmeyen özellik kolayca çıkarılabilir

**Neden Adapter Değil?**
Adapter, farklı arayüzleri uyumlu hale getirir. Burada arayüz aynı, davranış ekliyoruz — bu Decorator'ın işi.

**Önce/Sonra:**

```python
# ❌ ÖNCE: Loglama gönderim koduna gömülü
print(f"[LOG] E-posta gönderme denemesi {deneme}/3")
# ... gönderim kodu ...
print(f"[LOG] E-posta başarıyla gönderildi")

# ✅ SONRA: Decorator ile ayrılmış
channel = EmailChannel()
channel = LoggingDecorator(channel)      # Loglama ekle
channel = EncryptionDecorator(channel)   # Şifreleme ekle
channel.execute(recipient, message)
```

**UML Diyagramı:** Bkz. `docs/diagrams/phase2_uml.md`

---

### 4. Facade Pattern

**Nerede:** `src/facade/notification_facade.py`

**Sorun:** Bildirim göndermek için kullanıcı kodunun Factory, Channel, Decorator, Config gibi detayları bilmesi gerekiyordu. Alt sistem karmaşıklığı kullanıcıya yansıyordu.

**Çözüm:** `NotificationFacade` sınıfı, tüm alt sistemleri tek bir `send()` metodu arkasına gizler.

**Kazanım:**
- Kullanıcı kodu basit: `facade.send("email", "a@b.com", "Merhaba!")`
- Alt sistem detayları gizli
- Merkezi retry, loglama, event yönetimi

**Önce/Sonra:**

```python
# ❌ ÖNCE: Kullanıcı her şeyi bilmeli
yonetici = BildirimYoneticisi()
yonetici.bildirim_gonder("email", "a@b.com", "mesaj", "yuksek")
# Retry, loglama, şifreleme hep karışık

# ✅ SONRA: Facade ile basit
facade = NotificationFacade()
facade.send("email", "a@b.com", "mesaj", encrypt=True)
```

---

## Faz 3 — Behavioral (Davranışsal) Örüntüler

### 5. Observer Pattern

**Nerede:** `src/observers/`

**Sorun:** Bildirim gönderiminden sonra yapılacak işlemler (loglama, istatistik güncelleme, hata uyarısı) doğrudan gönderim koduna gömülüydü. Yeni bir "sonrası işlemi" eklemek mevcut kodu değiştirmeyi gerektiriyordu.

**Çözüm:** `EventManager` sınıfı event'leri yönetir. `EventListener` arayüzünü uygulayan sınıflar event'lere abone olur:
- `LogListener`: Event'leri loglar
- `StatisticsListener`: İstatistik toplar
- `RetryAlertListener`: Başarısız bildirimlerde uyarı verir

**⭐ OCP Gösterimi:** `StatisticsListener` ve `RetryAlertListener`, `EventManager` veya diğer listener'ları **hiç değiştirmeden** eklendi. Bu, Open/Closed Principle'ın somut kanıtıdır.

**Kazanım:**
- Yeni dinleyici eklemek = yeni sınıf + subscribe (mevcut kod değişmez)
- Bileşenler loosely coupled
- Test edilebilirlik artırılmış

**UML Diyagramı:** Bkz. `docs/diagrams/phase3_uml.md`

---

### 6. Strategy Pattern

**Nerede:** `src/strategies/`

**Sorun:** Retry (tekrar deneme) mantığı her bildirim tipinin if bloğuna copy-paste edilmişti. Farklı retry davranışları (hemen, üstel bekleme, sabit aralık) için if-else gerekliydi. Ayrıca önceliklendirme mantığı da sabit kodlanmıştı.

**Çözüm:** İki strateji ailesi:

**Retry Stratejileri:**
- `ImmediateRetryStrategy`: Bekleme yok (hemen tekrar dene)
- `ExponentialBackoffStrategy`: Üstel bekleme (1s → 2s → 4s)
- `FixedIntervalStrategy`: Sabit aralık (2s → 2s → 2s)

**Önceliklendirme Stratejileri:**
- `DefaultPriorityStrategy`: Her zaman "normal"
- `KeywordPriorityStrategy`: Mesajdaki anahtar kelimelere göre
- `VIPPriorityStrategy`: Alıcı VIP listesindeyse

**Kazanım:**
- Runtime'da strateji değiştirilebilir: `facade.set_retry_strategy(ExponentialBackoffStrategy())`
- Yeni strateji = yeni sınıf (mevcut kod değişmez)
- Her strateji bağımsız test edilebilir

---

### 7. Template Method Pattern

**Nerede:** `src/channels/base.py` → `execute()` metodu

**Sorun:** Her bildirim kanalında benzer adımlar (doğrulama → formatlama → gönderim) tekrar ediyordu, ama her biri farklı şekilde yapılıyordu. Ortak bir akış yoktu.

**Çözüm:** `NotificationChannel.execute()` metodu, gönderim iş akışının iskeletini tanımlar:
1. `validate()` — Alıcı ve mesaj doğrulaması
2. `format_message()` — Mesajı kanala uygun formata çevir
3. `do_send()` — Gerçek gönderim

Her kanal (Email, SMS, Push) bu adımları kendi ihtiyaçlarına göre uygular.

**Kazanım:**
- Gönderim akışı tutarlı (her kanal aynı adımları takip eder)
- Yeni kanal eklerken akışı yeniden yazmaya gerek yok
- Sadece kanala özgü adımlar override edilir

---

## Özet Tablo

| # | Pattern | Kategori | Dosya | Çözdüğü Sorun |
|---|---------|----------|-------|---------------|
| 1 | Factory Method | Creational | `services/factory.py` | if-else ile nesne oluşturma |
| 2 | Singleton | Creational | `services/config.py` | Hardcoded konfigürasyon |
| 3 | Decorator | Structural | `decorators/` | Gömülü cross-cutting concerns |
| 4 | Facade | Structural | `facade/` | Karmaşık alt sistem arayüzü |
| 5 | Observer | Behavioral | `observers/` | Sıkı bağlı event yönetimi |
| 6 | Strategy | Behavioral | `strategies/` | Copy-paste retry/önceliklendirme |
| 7 | Template Method | Behavioral | `channels/base.py` | Tekrar eden gönderim akışı |
