# BLM101 Bilgisayar Mühendisliğine Giriş - Dönem Projesi

## Öğrenci Bilgileri
* **Ad Soyad:** Faruk Nafiz Yüksel
* **Öğrenci Numarası:** 26360859042
* **Bölüm:** Bilgisayar Mühendisliği

## Proje Konusu
**3. Proje - Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler (Bit Maskeleme Paneli)**

Bu proje, 8 farklı donanım bileşeninin (Güç, Wi-Fi, Bluetooth, Kamera, Mikrofon, GPS, Hoparlör, Ekran) açık/kapalı durumlarını tek bir 8-bitlik tamsayı (1 Bayt) üzerinde tutan ve bitwise (bit düzeyinde) mantıksal operatörlerle kontrol eden konsol tabanlı bir simülatördür.

## Kurulum ve Çalıştırma
* **Gereksinimler:** Python 3.x (Herhangi bir harici kütüphane gerektirmez).
* **Çalıştırma:**
  1. Repoyu bilgisayarınıza indirin veya `src/main.py` dosyasını açın.
  2. Terminal üzerinden dosya dizinine giderek aşağıdaki komutu çalıştırın:
     ```bash
     python src/main.py
     ```

## Proje ve Algoritma Açıklaması

### Temel Mantık (Bit Maskeleme)
Program başlangıçta tüm donanımları kapalı kabul ederek `durum = 0` (ikilik tabanda `00000000`) değerini atar. Sağdan sola `0`'dan `7`'ye kadar her bir bit, `donanimlar` listesindeki bir donanımı temsil eder (`0` = Kapalı, `1` = Açık). Diğer bitlerin durumunu bozmadan yalnızca hedef bite müdahale etmek için `1 << bit_no` kaydırma işlemiyle bit maskesi üretilir.

### Kullanılan Fonksiyonlar
* `ozellik_ac(sayi, bit_no)`: Seçilen bit için maske üretir ve **Bitwise OR (`|`)** operatörü kullanarak ilgili biti `1` (Açık) yapar.
* `ozellik_kapat(sayi, bit_no)`: Üretilen maskeyi **Bitwise NOT (`~`)** ile tersine çevirir ve **Bitwise AND (`&`)** operatörü ile yalnızca hedef biti `0` (Kapalı) durumuna getirir.
* `ozellik_tersle(sayi, bit_no)`: **Bitwise XOR (`^`)** operatörü kullanarak ilgili bit `0` ise `1`, `1` ise `0` yapar.
* `durum_goster(sayi)`: Mevcut tamsayıyı `bin()` ve `.zfill(8)` metotlarıyla 8 haneli ikilik formata dönüştürür, kutucuk görünümünde ekrana basar ve `&` operatörüyle her bir donanımın açık/kapalı durumunu listeler.
