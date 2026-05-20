"""
Bildirim Yönetim Sistemi
Tüm bildirim işlemleri bu dosyada yapılır.

NOT: Bu dosya projenin ilk halidir (Faz 0).
Hiçbir tasarım örüntüsü uygulanmamıştır.
Sorunları görmek için PROBLEMS.md dosyasına bakın.
"""

import time
import random


class BildirimYoneticisi:
    """Tüm bildirim işlemlerini yöneten ana sınıf.
    
    Sorunlar:
    - Tüm bildirim tipleri tek sınıfta
    - if-else zincirleri ile tip kontrolü
    - Ayarlar hardcoded
    - Retry mantığı her yerde tekrar ediyor
    - Loglama print ile yapılıyor
    """
    
    def __init__(self):
        # E-posta ayarları (hardcoded - kötü pratik)
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587
        self.email_kullanici = "sistem@firma.com"
        self.email_sifre = "sifre123"
        
        # SMS ayarları (hardcoded - kötü pratik)
        self.sms_api_key = "abc123xyz"
        self.sms_api_url = "https://api.smsservisi.com/send"
        
        # Push ayarları (hardcoded - kötü pratik)
        self.push_api_key = "push_key_456"
        self.push_api_url = "https://api.pushservisi.com/send"
        
        # Gönderim geçmişi
        self.gonderim_gecmisi = []
    
    def bildirim_gonder(self, tip, alici, mesaj, oncelik="normal"):
        """Bildirim gönderir.
        
        Sorun: Devasa bir metot, tüm tipler if-else ile kontrol ediliyor.
        Her tip için aynı retry mantığı copy-paste edilmiş.
        """
        print(f"[LOG] Bildirim gönderimi başlatılıyor: {tip} -> {alici}")
        
        if tip == "email":
            # --- E-posta gönderimi ---
            print(f"[LOG] E-posta hazırlanıyor...")
            print(f"[LOG] SMTP sunucusuna bağlanılıyor: {self.smtp_server}:{self.smtp_port}")
            
            # E-posta doğrulama
            if "@" not in alici:
                print(f"[HATA] Geçersiz e-posta adresi: {alici}")
                return False
            
            # Mesajı HTML formatına çevir
            html_mesaj = f"<html><body><p>{mesaj}</p></body></html>"
            
            # Retry mantığı (copy-paste #1)
            basarili = False
            deneme = 0
            while not basarili and deneme < 3:
                try:
                    deneme += 1
                    print(f"[LOG] E-posta gönderme denemesi {deneme}/3")
                    # Gönderim simülasyonu
                    if random.random() > 0.3:
                        print(f"[LOG] E-posta başarıyla gönderildi: {alici}")
                        basarili = True
                    else:
                        print(f"[LOG] E-posta gönderilemedi, tekrar deneniyor...")
                        time.sleep(1)
                except Exception as e:
                    print(f"[HATA] E-posta hatası: {e}")
                    time.sleep(1)
            
            # Geçmişe kaydet
            self.gonderim_gecmisi.append({
                "tip": "email",
                "alici": alici,
                "mesaj": mesaj,
                "durum": "basarili" if basarili else "basarisiz",
                "zaman": time.time()
            })
        
        elif tip == "sms":
            # --- SMS gönderimi ---
            print(f"[LOG] SMS hazırlanıyor...")
            print(f"[LOG] SMS API'sine bağlanılıyor: {self.sms_api_url}")
            
            # SMS doğrulama
            if not alici.startswith("+"):
                print(f"[HATA] Geçersiz telefon numarası: {alici}")
                return False
            
            # Mesaj uzunluk kontrolü
            if len(mesaj) > 160:
                print(f"[UYARI] SMS mesajı 160 karakterden uzun, kısaltılıyor...")
                mesaj = mesaj[:157] + "..."
            
            # Retry mantığı (copy-paste #2 - aynı kod tekrar)
            basarili = False
            deneme = 0
            while not basarili and deneme < 3:
                try:
                    deneme += 1
                    print(f"[LOG] SMS gönderme denemesi {deneme}/3")
                    if random.random() > 0.3:
                        print(f"[LOG] SMS başarıyla gönderildi: {alici}")
                        basarili = True
                    else:
                        print(f"[LOG] SMS gönderilemedi, tekrar deneniyor...")
                        time.sleep(1)
                except Exception as e:
                    print(f"[HATA] SMS hatası: {e}")
                    time.sleep(1)
            
            # Geçmişe kaydet (aynı kod tekrar)
            self.gonderim_gecmisi.append({
                "tip": "sms",
                "alici": alici,
                "mesaj": mesaj,
                "durum": "basarili" if basarili else "basarisiz",
                "zaman": time.time()
            })
        
        elif tip == "push":
            # --- Push bildirim gönderimi ---
            print(f"[LOG] Push bildirim hazırlanıyor...")
            print(f"[LOG] Push API'sine bağlanılıyor: {self.push_api_url}")
            
            # Push doğrulama
            if not alici:
                print(f"[HATA] Geçersiz kullanıcı ID: {alici}")
                return False
            
            # Retry mantığı (copy-paste #3 - yine aynı kod)
            basarili = False
            deneme = 0
            while not basarili and deneme < 3:
                try:
                    deneme += 1
                    print(f"[LOG] Push gönderme denemesi {deneme}/3")
                    if random.random() > 0.3:
                        print(f"[LOG] Push bildirim başarıyla gönderildi: {alici}")
                        basarili = True
                    else:
                        print(f"[LOG] Push gönderilemedi, tekrar deneniyor...")
                        time.sleep(1)
                except Exception as e:
                    print(f"[HATA] Push hatası: {e}")
                    time.sleep(1)
            
            # Geçmişe kaydet (aynı kod tekrar)
            self.gonderim_gecmisi.append({
                "tip": "push",
                "alici": alici,
                "mesaj": mesaj,
                "durum": "basarili" if basarili else "basarisiz",
                "zaman": time.time()
            })
        
        else:
            print(f"[HATA] Bilinmeyen bildirim tipi: {tip}")
            return False
        
        # Öncelik kontrolü (her tip için tekrar)
        if oncelik == "yuksek":
            print(f"[LOG] Yüksek öncelikli bildirim - ek işlem yapılıyor")
            if tip == "email":
                print(f"[LOG] Yüksek öncelik: E-posta tekrar gönderiliyor...")
            elif tip == "sms":
                print(f"[LOG] Yüksek öncelik: SMS tekrar gönderiliyor...")
            elif tip == "push":
                print(f"[LOG] Yüksek öncelik: Push tekrar gönderiliyor...")
        
        return basarili
    
    def gecmisi_goster(self):
        """Gönderim geçmişini gösterir."""
        print("\n" + "=" * 50)
        print("GÖNDERİM GEÇMİŞİ")
        print("=" * 50)
        for kayit in self.gonderim_gecmisi:
            print(f"  Tip: {kayit['tip']:6s} | Alıcı: {kayit['alici']:25s} | "
                  f"Durum: {kayit['durum']:10s} | Mesaj: {kayit['mesaj'][:40]}")
        print(f"\n  Toplam gönderim: {len(self.gonderim_gecmisi)}")
        print("=" * 50)
    
    def toplu_bildirim_gonder(self, alicilar, mesaj, tip="email"):
        """Birden fazla alıcıya bildirim gönderir."""
        print(f"\n[LOG] Toplu bildirim başlatılıyor: {len(alicilar)} alıcı")
        basarili_sayisi = 0
        for alici in alicilar:
            sonuc = self.bildirim_gonder(tip, alici, mesaj)
            if sonuc:
                basarili_sayisi += 1
        print(f"[LOG] Toplu gönderim tamamlandı: {basarili_sayisi}/{len(alicilar)} başarılı")
        return basarili_sayisi
    
    def istatistik_goster(self):
        """Basit istatistik gösterir."""
        toplam = len(self.gonderim_gecmisi)
        basarili = sum(1 for k in self.gonderim_gecmisi if k["durum"] == "basarili")
        basarisiz = toplam - basarili
        
        print(f"\n--- İstatistikler ---")
        print(f"Toplam: {toplam}")
        print(f"Başarılı: {basarili}")
        print(f"Başarısız: {basarisiz}")
        if toplam > 0:
            print(f"Başarı oranı: %{(basarili/toplam)*100:.1f}")


# === Ana Program ===
if __name__ == "__main__":
    yonetici = BildirimYoneticisi()
    
    print("\n" + "*" * 60)
    print("BİLDİRİM SİSTEMİ - FAZ 0 (Tasarım Örüntüsü Yok)")
    print("*" * 60)
    
    # Tek tek bildirim gönderimi
    print("\n--- Tekli Bildirimler ---")
    yonetici.bildirim_gonder("email", "ahmet@example.com", "Siparişiniz onaylandı!")
    print()
    yonetici.bildirim_gonder("sms", "+905551234567", "Kargonuz yola çıktı.")
    print()
    yonetici.bildirim_gonder("push", "user_123", "Yeni kampanya: %50 indirim!")
    
    # Yüksek öncelikli bildirim
    print("\n--- Yüksek Öncelikli Bildirim ---")
    yonetici.bildirim_gonder("email", "vip@example.com", 
                              "Acil: Hesabınıza giriş yapıldı!", oncelik="yuksek")
    
    # Hatalı kullanım denemeleri
    print("\n--- Hatalı Kullanım ---")
    yonetici.bildirim_gonder("whatsapp", "user", "Test")  # Bilinmeyen tip
    yonetici.bildirim_gonder("email", "gecersiz_adres", "Test")  # Geçersiz email
    
    # Toplu bildirim
    print("\n--- Toplu Bildirim ---")
    alicilar = ["user1@mail.com", "user2@mail.com", "user3@mail.com"]
    yonetici.toplu_bildirim_gonder(alicilar, "Sistem bakımı yapılacaktır.")
    
    # Geçmiş ve istatistikler
    yonetici.gecmisi_goster()
    yonetici.istatistik_goster()
