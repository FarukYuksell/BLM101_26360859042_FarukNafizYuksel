durum = 0
donanimlar = ["Güç", "Wi-Fi", "Bluetooth", "Kamera", "Mikrofon", "GPS", "Hoparlör", "Ekran"]

# biti 1 yapar
def ozellik_ac(sayi, bit_no):
    maske = 1<<bit_no
    return sayi | maske
# biti 0 yapar
def ozellik_kapat(sayi, bit_no):
    maske = ~(1 << bit_no)
    return sayi&maske

# tersine cevirir
def ozellik_tersle(sayi, bit_no):
    return sayi ^ (1 << bit_no)


# durumu ekrana basan fonksiyon
def durum_goster(sayi):
    ikilik = bin(sayi).replace("0b","").zfill(8)
    
    kutucuklar = ""
    for bit in ikilik:
        kutucuklar = kutucuklar + "[" + bit + "] "
    print("\n--- DONANIM DURUM PANELI ---")
    print("Bayt Gorunumu:", kutucuklar, "(Onluk:", sayi, ")")
    
    for i in range(8):
        if sayi & (1<<i) > 0:
            print("Bit " + str(i) + " (" + donanimlar[i] + "): ACIK")
        else:
            print("Bit " + str(i) + " (" + donanimlar[i] + "): KAPALI")
    print("-------------------------\n")

durum_goster(durum)

# ana menu dongusu
while True:
    print("1 - Durumları Gör")
    print("2 - Bir Özelliği Aç (OR |)")
    print("3 - Bir Özelliği Kapat (AND & NOT ~)")
    print("4 - Bir Özelliği Tersine Çevir (XOR ^)")
    print("0 - Çıkış")
    secim = input("Seciminiz (0-4): ")
    
    if secim == "0":
        print("Cikis yapiliyor...")
        break
    elif secim == "1":
        durum_goster(durum)
        
    elif secim=="2" or secim=="3" or secim=="4":
        for i in range(8):
            print(i, "-", donanimlar[i])
            
        bit_giris = input("Islem yapilacak bit numarasi (0-7): ")
        
        if bit_giris.isdigit():
            bit_no = int(bit_giris)
            if bit_no >= 0 and bit_no <= 7:
                if secim == "2":
                    durum = ozellik_ac(durum, bit_no)
                elif secim == "3":
                    durum = ozellik_kapat(durum, bit_no)
                elif secim == "4":
                    durum = ozellik_tersle(durum, bit_no)
                durum_goster(durum)
            else:
                print("Hata: 0 ile 7 arasi bir sayi girin!\n")
        else:
            print("Hata: Sadece rakam girin!\n")
    else:
        print("Gecersiz secim!\n")
