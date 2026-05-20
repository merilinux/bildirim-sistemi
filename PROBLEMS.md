Faz 0
Bu bölümde projenin en başında yazdığım src/bildirim.py dosyasındaki başlangıç kodunun tasarım sorunlarını inceliyorum.

Benim Tespitlerim 
Projeyi geliştirirken kodda doğrudan hissettiğim ve çalışmamı zorlaştıran pratik sorunlar şunlardı:

1. Aşırı Uzun ve Karmaşık Metotlar
Durum: bildirim_gonder() metodu tek başına 100 satırı aşıyor.
Sıkıntı: Kodun takibi çok zor. Ne yaptığını anlamak için her seferinde baştan sona okumam gerekiyor.

2. Yeni Özellik Eklemenin Riskli Olması
Durum: WhatsApp gibi yeni bir kanal eklemek için o devasa metodun içine yeni bir elif bloğu yazmam gerekiyor.
Sıkıntı: Kod zaten karmaşık olduğu için, araya girip bir şeyi bozma riskim çok yüksek.

3. Kod Tekrarı
Durum: E-posta, SMS ve push bölümlerine "tekrar deneme (retry)" kodunu birebir kopyalamışım.
Sıkıntı: Mantıkta bir değişiklik yaparsam üç yeri birden bulup değiştirmem lazım. Birini unutsam sistem hata verecek.

4. Ayarların Koda Gömülü oluşu
Durum: SMTP sunucusu veya API şifreleri direkt kodun içinde sabit yazıyor.
Sıkıntı: Test ortamından canlı sunucuya geçerken kodu açıp değerleri tek tek elle değiştirmek zorunda kalıyorum.

5. Test yazman ın zorlugu
Durum: Tüm işlemler tek bir sınıfa ve metoda yığılmış durumda.
Sıkıntı: Sadece e-posta gönderimini test etmek istesem bile bütün sistemi ayağa kaldırmam gerekiyor. Sınıfları izole edemiyorum.

Aİ Analizi
Sorunum: "Bu kodda hangi tasarım sorunlarını görüyorsun? Hangi tasarım örüntüleri (pattern) bu sorunları çözer?"
benim yazdığım kodun arka planındaki mimari hatalara dair tespitleri şunlar oldu:

1. Single Responsibility Principle (SRP) İhlali & God Class
Teşhis: BildirimYoneticisi sınıfı hem bildirim atıyor, hem log tutuyor, hem ayarları yönetiyor. Her şeyi yapan bir "Tanrı Sınıf" olmuş.
Önerilen Çözüm: Sorumlulukları küçük sınıflara bölmek ve dışarıya Facade Pattern ile basit bir arayüz sunmak.

2. Open/Closed Principle (OCP) İhlali
Teşhis: Yeni bir tip eklemek için mevcut kodu değiştirmem gerekiyor ("Değişikliğe kapalı, gelişime açık" kuralı çiğnenmiş).
Önerilen Çözüm: Factory Method ve Strategy Pattern kullanarak yeni tipleri mevcut kodu bozmadan eklemek.

3. DRY (Don't Repeat Yourself) İhlali
Teşhis: Tekrar eden retry ve loglama mantıkları bakım maliyetini artırıyor.
Önerilen Çözüm: Template Method ile ortak akışı belirlemek.

4. Tight Coupling (Sıkı Bağlılık)
Teşhis: Gönderim, loglama ve ayar mekanizmaları birbirine çok sıkı bağlı. Test yazılamamasının ana sebebi bu.
Önerilen Çözüm: Observer Pattern ile bileşenlerin bağlarını koparıp bağımsızlaştırmak.

5. Magic Strings Kullanımı
Teşhis: Tip kontrolünü if tip == "email" şeklinde metinlerle yapmışım. Ufak bir harf hatası (örn: "emial") kodu patlatır.
Önerilen Çözüm: Enum yapıları kullanarak tip güvenliği sağlamak.

7. Hardcoded Configuration
Teşhis: Ayarların sınıfa doğrudan verilmesi esnekliği bitiriyor.
Önerilen Çözüm: Singleton Pattern ile merkezi bir ayar mekanizması kurmak.

Ben geliştirme sırasında ayağıma dolanan somut ve pratik sorunlara (kod uzunluğu, test edememe, kopyala-yapıştır eziyeti) odaklandım.

Yapay zeka ise bu pratik sorunların kök nedenlerini (SOLID prensip ihlalleri) buldu ve mimari hastalıkların teşhisini koydu.

 Kendi tespit ettiğim "belirtiler" ile AI'ın koyduğu "teşhisleri" birleştirince, projeyi hangi Tasarım Örüntüleri (Design Patterns) ile refactor etmem gerektiği net bir şekilde ortaya çıktı.


