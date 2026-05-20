# 📬 Bildirim Sistemi — Tasarım Örüntüleri Projesi

**Konu:** A — Bildirim Sistemi  
**Gerekçe:** Bildirim sistemi, tüm tasarım örüntüsü kategorilerini (Creational, Structural, Behavioral) doğal bir bağlamda uygulamak için ideal bir alan sunar. E-posta, SMS ve push bildirimlerinin if-else ile yönetilmesi sorunu, tasarım örüntülerinin neden gerekli olduğunu somut şekilde gösterir.

---

## 🏗️ Mimari Diyagram

```mermaid
graph TB
    subgraph "Kullanıcı Kodu"
        Client["Client / main.py"]
    end
    
    subgraph "Facade (Faz 2)"
        Facade["NotificationFacade"]
    end
    
    subgraph "Creational (Faz 1)"
        Factory["NotificationChannelFactory"]
        Config["Config (Singleton)"]
    end
    
    subgraph "Channels"
        Base["NotificationChannel (ABC)\nTemplate Method: execute()"]
        Email["EmailChannel"]
        SMS["SMSChannel"]
        Push["PushChannel"]
    end
    
    subgraph "Structural (Faz 2)"
        DecBase["NotificationDecorator"]
        LogDec["LoggingDecorator"]
        EncDec["EncryptionDecorator"]
    end
    
    subgraph "Behavioral (Faz 3)"
        EventMgr["EventManager (Observer)"]
        Listeners["LogListener\nStatisticsListener\nRetryAlertListener"]
        Strategy["RetryStrategy"]
        Strategies["ImmediateRetry\nExponentialBackoff\nFixedInterval"]
    end
    
    Client --> Facade
    Facade --> Factory
    Facade --> EventMgr
    Facade --> Strategy
    Factory --> Email
    Factory --> SMS
    Factory --> Push
    Email --> Config
    SMS --> Config
    Push --> Config
    Base --> Email
    Base --> SMS
    Base --> Push
    DecBase --> LogDec
    DecBase --> EncDec
    Facade --> DecBase
    EventMgr --> Listeners
    Strategy --> Strategies
```

---

## 📋 Kullanılan Tasarım Örüntüleri

| # | Pattern | Kategori | Açıklama |
|---|---------|----------|----------|
| 1 | **Factory Method** | Creational | Bildirim kanallarının (email, SMS, push) oluşturulmasını merkezi factory sınıflarına devreder |
| 2 | **Singleton** | Creational | Uygulama konfigürasyonunun tek bir noktadan yönetilmesini sağlar |
| 3 | **Decorator** | Structural | Bildirim kanallarına loglama ve şifreleme gibi özellikleri dinamik olarak ekler |
| 4 | **Facade** | Structural | Karmaşık alt sistemi basit bir arayüz arkasına gizler |
| 5 | **Observer** | Behavioral | Bildirim olaylarını dinleyicilere loosely-coupled şekilde iletir |
| 6 | **Strategy** | Behavioral | Retry ve önceliklendirme algoritmalarını değiştirilebilir kılar |
| 7 | **Template Method** | Behavioral | Bildirim gönderim akışının iskeletini tanımlar |

---

## 🚀 Nasıl Çalıştırılır

### Gereksinimler
- Python 3.10 veya üzeri
- pip

### Kurulum
```bash
# Repository'yi klonlayın
git clone https://github.com/KULLANICI_ADI/bildirim-sistemi.git
cd bildirim-sistemi

# Bağımlılıkları yükleyin
pip install -r requirements.txt
```

### Çalıştırma
```bash
# Faz 0 - Başlangıç kodunu çalıştır
python src/bildirim.py

# Tam demo (tüm pattern'ler)
python -m src.main
```

### Testler
```bash
# Tüm testleri çalıştır
python -m pytest tests/ -v

# Belirli bir test dosyasını çalıştır
python -m pytest tests/test_fabrika.py -v
python -m pytest tests/test_dekorator.py -v
python -m pytest tests/test_gozlemci.py -v
python -m pytest tests/test_strateji.py -v
```

---

## 📁 Proje Yapısı

```
├── README.md                  ← Bu dosya
├── PATTERNS.md               ← Her örüntünün belgelenmesi
├── PROBLEMS.md               ← Başlangıç kodunun analizi (Faz 0)
├── requirements.txt          ← Python bağımlılıkları
├── src/
│   ├── bildirim.py           ← Faz 0: Tasarım örüntüsüz başlangıç kodu
│   ├── main.py               ← Tüm pattern'lerin demo uygulaması
│   ├── models/               ← Veri modelleri
│   ├── channels/             ← Bildirim kanalları (Factory + Template Method)
│   ├── services/             ← Factory ve Singleton
│   ├── decorators/           ← Decorator pattern
│   ├── facade/               ← Facade pattern
│   ├── observers/            ← Observer pattern
│   └── strategies/           ← Strategy pattern
├── tests/                    ← Birim testleri
├── docs/
│   ├── diagrams/             ← UML diyagramları
│   └── ai-log/               ← AI kullanım günlükleri
└── .github/workflows/ci.yml  ← GitHub Actions CI
```

---

## 🌿 Branch Yapısı

- `main` → Temiz, merge edilmiş son durum
- `phase-1` → Creational pattern çalışması (Factory Method, Singleton)
- `phase-2` → Structural pattern çalışması (Decorator, Facade)
- `phase-3` → Behavioral pattern çalışması (Observer, Strategy, Template Method)
