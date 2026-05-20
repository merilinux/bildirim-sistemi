# Faz 2 — AI Kullanım Günlüğü

## AI'a Sorulan Sorular ve Yanıtlar

### Soru 1: Pattern Seçimi

**Prompt:**
> "Bildirim kanallarıma loglama ve şifreleme eklemek istiyorum. Adapter pattern burada uygun mu, yoksa Decorator mı? Farkını açıkla."

**AI Yanıtı (Özet):**
AI, Decorator pattern'ini önerdi:
- **Adapter:** Farklı bir arayüzü mevcut sisteme uyumlu hale getirir. Örneğin, 3. parti bir SMS API'sinin arayüzünü bizim NotificationChannel arayüzüne uydurmak.
- **Decorator:** Mevcut arayüzü koruyarak üzerine yeni davranış ekler. Loglama ve şifreleme tam olarak bu: mevcut gönderim davranışına ek özellikler ekleme.

Sonuç: Burada arayüz uyumsuzluğu yok, davranış ekleme var → Decorator doğru seçim.

**Uyguladığım:**
AI'ın önerisini kabul ettim. Adapter yerine Decorator kullandım çünkü:
1. Arayüz zaten uyumlu (NotificationChannel)
2. Yapılan iş "ek davranış ekleme" (loglama, şifreleme)
3. Decorator'lar zincirleme bağlanabilir — bu esneklik Adapter'da yok

---

### Soru 2: Facade Gerekliliği

**Prompt:**
> "Sistemim büyüdükçe kullanıcı kodundan Factory, Channel, Decorator, Config gibi sınıfları yönetmek zorlaşıyor. Bunu basitleştirmek için ne yapmalıyım?"

**AI Yanıtı (Özet):**
AI, Facade pattern önerdi:
- Alt sistemlerin karmaşıklığını tek bir basit arayüz arkasına gizler
- Kullanıcı kodu sadece Facade ile etkileşir
- Alt sistemler hâlâ doğrudan erişilebilir (gerekirse)

**Uyguladığım:**
Facade'ı uyguladım. AI'ın önerisine ek olarak:
- Facade'a retry mekanizması ekledim
- Event management (Observer) entegrasyonu ekledim
- Gönderim istatistikleri özelliği ekledim

Bunlar AI'ın ilk önerisinde yoktu, ihtiyaç duydukça kendim ekledim.

---

### AI'ın Yanlış/Eksik Önerisi

**Durum:** AI ilk başta Facade içinde retry mantığını basit bir for döngüsüyle yazmamı önerdi. Ancak retry davranışının (bekleme süresi, strateji) farklı senaryolarda değişebileceğini düşündüm. Bu yüzden retry mantığını Faz 3'te Strategy pattern ile soyutlamaya karar verdim.

AI'ın önerisi teknik olarak yanlış değildi, ama kısa vadeli bir çözümdü. Benim kararım daha uzun vadeli ve genişletilebilir.

---

## Özet

| Konu | AI'ın Önerisi | Benim Kararım | Fark |
|------|--------------|---------------|------|
| Loglama/Şifreleme | Decorator | Decorator | Aynı |
| Adapter vs Decorator | Decorator (doğru) | Kabul ettim | Aynı |
| Facade | Basit facade | Event + Retry + Stats ekledim | Farklı — ben genişlettim |
| Retry mekanizması | For döngüsü | Strategy pattern'e erteledim | ❌ AI eksik önerdi |
