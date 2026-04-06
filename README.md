# Alarm / Hatırlatıcı uygulasması:

Kullanıcının belirlediği süre sonunda ekrana bir mesaj gösterir.

# Özellikler:

 Belirli saniye kadar bekler
 Süre bitince mesaj gösterir
 Kullanıcıdan mesaj alır

# Gereksinimler:

 Python 3

Ekstra bir kütüphane gerekmmez!!!

# Kullanım:

Programı çalıştırmak için:

python main.py

Program çalıştığında:

1. Kaç saniye bekleneceği sorulur
2. Süre bittikten sonra gösterilecek mesaj istenir

# Nasıl çalışır?

 Kullanıcıdan saniye cinsinden süre alınır
 Girilen değer kontrol edilir (sayı mı ve 0’dan büyük mü)
 Program belirtilen süre kadar bekler
 Süre dolunca mesaj ekrana yazdırılır

# Örnek:

How many seconds to wait? 5
What message should appear? Kalk!

Waiting...

Time is up!
Kalk!

# Proje Yapısı

 `main.py` → Kullanıcıdan veri alır ve programı başlatır
 `timer.py` → Zamanlayıcıyı çalıştırır ve mesajı gösterir

# önemli Notlar

 Süre boyunca program beklemede kalır
 Negatif veya hatalı girişlerde uyarı verir
 Veriler kaydedilmez, sadece anlık çalışır
