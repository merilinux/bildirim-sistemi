
Faz 1 — Yaratımsal (Creational) Kalıplar
1. Factory Method Pattern
Dosya: src/services/factory.py

Problem: Eskiden hangi kanaldan email, sms, push bildirim atacağımıza bildirim_gonder() içinde devasa bir if-else bloğuyla karar veriyorduk. Sisteme yeni bir kanal eklemek istediğimizde sürekli bu metodu kurcalamamız gerekiyordu.

Çözüm : Her bildirim kanalı için kendi Factory sınıfını yazdık (örneğin e-posta için EmailChannelFactory). Artık yeni bir kanal ekleyeceğimiz zaman eski koda hiç dokunmuyoruz, sadece yeni bir Factory sınıfı yazıp geçiyoruz.

# Eski if-else yığını yerine artık böyle çalışıyor:
factory = get_factory("email") 
channel = factory.create_channel() 
channel.execute(recipient, message)
2. Singleton Pattern
Dosya: src/services/config.py

Problem: SMTP sunucu adresi veya API şifreleri gibi ayarlar kodun içine doğrudan (hardcoded) yazılmıştı. Ayarı değiştirmek eziyetti.

Çözüm: Config sınıfını Singleton kalıbıyla baştan yazdık. Program çalıştığı sürece hafızada sadece tek bir Config nesnesi oluyor. Bütün sınıflar ayarları bu tek merkezden çekiyor.

Python
# Her yerde aynı instance'ı kullanıyoruz
config = Config() 
smtp_ayari = config.get("smtp_server")
Faz 2 — Yapısal (Structural) Kalıplar
3. Decorator Pattern
Dosya: src/decorators/

Problem: Bildirim gönderirken log tutma veya mesajı şifreleme gibi işlemler direkt gönderim kodunun içine yazılmıştı. Kod çorbaya dönmüştü.

Çözüm: Temel gönderim sınıfını dışarıdan saran dekoratörler (LoggingDecorator, EncryptionDecorator) oluşturduk. İstersek mesaja sadece log ekliyoruz, istersek hem log hem şifreleme ekliyoruz. Ana sınıfın kodunu hiç değiştirmeden ona yeni yetenekler kazandırmış olduk. (Not: Hoca neden Adapter kullanmadın derse, "Adapter farklı arayüzleri uydurur, ben burada var olan arayüze yeni davranış ekledim o yüzden Decorator seçtim" diyebilirsin).

4. Facade Pattern
Dosya: src/facade/notification_facade.py

Problem: Sistemin kullanımı çok zordu. Basit bir e-posta atmak için bile Factory çağırmak, Config okumak, Decorator ayarlamak gerekiyordu.

Çözüm ve Faydası: Bütün bu karmaşıklığı saklayan bir NotificationFacade sınıfı yazdık. Arka plandaki onca işlemi tek bir send() metodunun arkasına gizledik. Kullanımı aşırı basitleşti.


# Kullanıcı arka planı bilmeden tek satırda işini hallediyor
facade = NotificationFacade()
facade.send("email", "a@b.com", "Selam!", encrypt=True)
Faz 3 — Davranışsal (Behavioral) Kalıplar
5. Observer Pattern
Dosya: src/observers/

Problem: Bildirim gittikten sonra istatistik tutma veya hata varsa uyarı verme işlemleri yine ana koda yapışıktı.

Çözüm : Sisteme bir EventManager ekledik. Bildirim gidince sistem ortaya bir "olay (event)" fırlatıyor. İstatistik veya log sınıfları da bunu dinleyip kendi üzerine düşeni yapıyor. Yeni bir özellik eklerken eski kodlara hiç dokunmuyoruz (Open/Closed prensibine tam uyuyor). Sınıflar birbirinden bağımsız hale geldi.

6. Strategy Pattern
Dosya: src/strategies/

Problem: Hata olunca tekrar deneme (retry) veya öncelik belirleme mantığı sürekli kopyala-yapıştır yapılmıştı.

Çözüm : Bu kuralları strateji sınıflarına böldük. Örneğin beklemeden denemek için ImmediateRetryStrategy, bekleyerek denemek için ExponentialBackoffStrategy yazdık. Program çalışırken bile stratejiyi anında değiştirebiliyoruz.

7. Template Method Pattern
Dosya: src/channels/base.py

Problem: Email, SMS veya Push gönderirken "doğrula -> formatla -> gönder" adımları hep aynıydı ama her sınıf kendi kafasına göre yazılmıştı.

Çözüm : Ana sınıfa (NotificationChannel) bir execute() iskeleti kurduk. Adımların sırasını orada sabitledik. Alt sınıflar sadece o adımların içini kendi ihtiyacına göre dolduruyor. Akış standartlaşmış oldu.

Özet Tablosu

Factory Method	Yaratımsal	Spagetti if-else bloklarından kurtuldum
Singleton	Yaratımsal	Ayarların tek merkezden yönetilmesini sağladım
Decorator	Yapısal	Kodu bozmadan log/şifreleme gibi özellikler ekledim
Facade	Yapısal	Karmaşık sistemi tek bir basit metoda indirdim
Observer	Davranışsal	İşlemleri birbirinden ayırdım
Strategy	Davranışsal	Tekrar deneme mantığını esnek hale getirdim
Template Method	Davranışsal	Gönderim adımlarını belli bir standarda oturttum
