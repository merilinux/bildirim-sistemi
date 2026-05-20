# Faz 0 — Başlangıç UML Diyagramı

## Sınıf Diyagramı

Faz 0'da tüm sorumluluk tek bir sınıfta toplanmış durumda (God Class):

```mermaid
classDiagram
    class BildirimYoneticisi {
        -smtp_server: str
        -smtp_port: int
        -email_kullanici: str
        -email_sifre: str
        -sms_api_key: str
        -sms_api_url: str
        -push_api_key: str
        -push_api_url: str
        -gonderim_gecmisi: list
        +bildirim_gonder(tip, alici, mesaj, oncelik) bool
        +gecmisi_goster() void
        +toplu_bildirim_gonder(alicilar, mesaj, tip) int
        +istatistik_goster() void
    }

    note for BildirimYoneticisi "God Class Anti-pattern:\nTek sınıf tüm sorumluluğu taşıyor.\nif-else zincirleri ile tip kontrolü.\nHardcoded konfigürasyon.\nCopy-paste retry mantığı."
```

## Sorunlar
- Tek sınıf, tek dosya
- Tüm bildirim tipleri if-else ile ayrılıyor
- Konfigürasyon, loglama, retry hep aynı sınıfta
- Genişleme = mevcut kodu değiştirme
