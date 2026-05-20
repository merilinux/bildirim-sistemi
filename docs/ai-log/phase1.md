# Faz 1 — AI Kullanım Günlüğü

## AI'a Sorulan Sorular ve Yanıtlar

### Soru 1: Nesne Oluşturma Sorunu

**Prompt:**
> "Bildirim sistemimdeki if-else zincirini kaldırmak için hangi Creational pattern'i kullanmalıyım? Factory Method mu, Abstract Factory mi? Farkını açıkla."

**AI Yanıtı (Özet):**
AI, Factory Method pattern'ini önerdi. Gerekçesi:
- Factory Method: Tek bir ürün ailesinin oluşturulması için. Her bildirim kanalı aynı arayüzü (NotificationChannel) uyguluyor.
- Abstract Factory: Birden fazla ilişkili ürün ailesi olsaydı (örneğin, her kanal için hem sender hem receiver oluşturmak gerekseydi) kullanılırdı.

Bizim durumumuzda sadece "kanal" oluşturuyoruz, bu yüzden Factory Method yeterli.

**Uyguladığım:**
AI'ın önerisini uyguladım çünkü mantıklıydı. Ek olarak bir `register_factory()` fonksiyonu ekledim — bu AI'ın önermediği bir şeydi. Bu fonksiyon sayesinde runtime'da yeni kanal tipleri kaydedilebilir.

---

### Soru 2: Singleton Gerekliliği

**Prompt:**
> "Konfigürasyon yönetimi için Singleton pattern uygun mu? Singleton'ın dezavantajları neler? Alternatif var mı?"

**AI Yanıtı (Özet):**
AI, Singleton'ın uygun olduğunu söyledi ama dezavantajlarını da belirtti:
- Global state oluşturur
- Test edilmesi zor olabilir
- Thread-safety dikkat gerektirir

Alternatif olarak Dependency Injection önerdi, ama bizim projenin kapsamı için Singleton'ın yeterli olduğunu belirtti.

**Uyguladığım:**
Singleton kullandım, ancak test edilebilirlik için `reset()` metodu ekledim. Bu, AI'ın "test zorluğu" uyarısına karşı aldığım bir önlem. AI bu çözümü direkt önermemişti, test dosyasında ihtiyaç olunca kendim ekledim.

---

### Soru 3: Kod Review

**Prompt:**
> "Bu Faz 1 kodumu review eder misin? Factory Method ve Singleton doğru uygulanmış mı?"

**AI Yanıtı (Özet):**
AI genel olarak uygulamayı doğru buldu. Şu önerileri yaptı:
1. Factory registry'yi dictionary tabanlı yapmak (zaten yapmıştım)
2. Type hint'ler eklemek (ekledim)
3. Docstring'leri genişletmek (ekledim)

**Uyguladığım:**
AI'ın önerilerinin çoğunu zaten uygulamıştım. Docstring'leri genişlettim.

---

## Özet

| Konu | AI'ın Önerisi | Benim Kararım | Fark |
|------|--------------|---------------|------|
| Pattern seçimi | Factory Method | Factory Method | Aynı |
| Registry mekanizması | Önermedi | register_factory() ekledim | Farklı — ben ekledim |
| Singleton testi | "Zor olabilir" dedi | reset() metodu ekledim | Farklı — ben çözüm buldum |
| Kod review | Genel onay | Docstring genişletme | Benzer |
