# -*- coding: utf-8 -*-
"""
Created on Mon May 18 12:20:13 2026

@author: PC
"""

import random  # Zar atmak (1-6 arası rastgele sayı) için
import os      # Ekranı temizleyip haritayı sabitlemek için

# OYUN AYARLARI
HEDEF_KARE = 20

# 4 taşın konumları: 0 = Evde, 1-19 = Pistte, 20 = Bitişte
oyuncular = {
    "Oyuncu A": {"taslar": [0, 0, 0, 0], "sembol": "A"},
    "Oyuncu B": {"taslar": [0, 0, 0, 0], "sembol": "B"}
}

def haritayi_ciz():
    """Şekilsiz, sadece piyon harfleri ve noktalardan oluşan haritayı çizer."""
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\n=== 2 KİŞİLİK 4 TAŞLI KIZMA BİRADER ===")
    print(f"Hedef Kare: {HEDEF_KARE} | Evdeki Taşlar: '0' | Bitişteki Taşlar: '{HEDEF_KARE}'\n")

    for isim, veri in oyuncular.items():
        print(f"--- {isim} Taşlarının Durumu ---")
        for i in range(4):
            durum_metni = "Evde (Bekliyor)" if veri["taslar"][i] == 0 else ("BİTTİ " if veri["taslar"][i] == HEDEF_KARE else f"{veri['taslar'][i]}. Karede")
            print(f"  {veri['sembol']}{i+1} Taşı -> {durum_metni}")
        
        # Yol görünümünü oluşturma
        yol = []
        for kare in range(1, HEDEF_KARE + 1):
            karede_kim_var = "."
            # Bu karede bu oyuncunun hangi taşı var kontrol et
            for i in range(4):
                if veri["taslar"][i] == kare:
                    karede_kim_var = f"{veri['sembol']}{i+1}"
                    break
            yol.append(karede_kim_var.ljust(3)) # Karakterlerin kaymaması için genişlik ayarı
            
        print(f"YOL: [{' '.join(yol)}]\n")
    print("=" * 60)

def hareket_edebilir_taslar(oyuncu_ismi, zar):
    """Oyuncunun o anki zara göre oynatabileceği taşların indekslerini listeler."""
    veri = oyuncular[oyuncu_ismi]
    secenekler = []

    for i in range(4):
        konum = veri["taslar"][i]
        # Taş evdeyse sadece 6 ile çıkabilir
        if konum == 0 and zar == 6:
            secenekler.append(i)
        # Taş pistteyse ve hedefi aşmıyorsa hareket edebilir
        elif 0 < konum < HEDEF_KARE and (konum + zar) <= HEDEF_KARE:
            secenekler.append(i)
            
    return secenekler

def hamle_yap(su_anki_oyuncu, rakip_oyuncu):
    """Zar atma, taş seçimi, ilerleme ve yeme mekanizması."""
    input(f"\n {su_anki_oyuncu} zar atmak için ENTER'a basın...")
    zar = random.randint(1, 6)
    print(f" Atılan Zar: {zar}")

    veri = oyuncular[su_anki_oyuncu]
    rakip_veri = oyuncular[rakip_oyuncu]

    # Oynatılabilecek taşları bul
    tas_secenekleri = hareket_edebilir_taslar(su_anki_oyuncu, zar)

    if not tas_secenekleri:
        print(f" Bu zarla yapabileceğiniz hiçbir hamle yok! Sıra {rakip_oyuncu}'ya geçiyor.")
        return

    # Taş seçimi yaptırma
    if len(tas_secenekleri) == 1:
        secilen_tas_indeks = tas_secenekleri[0]
        print(f" Tek geçerli hamle olduğu için otomatik olarak {veri['sembol']}{secilen_tas_indeks+1} oynatılıyor.")
    else:
        while True:
            try:
                print(f"Oynatabileceğiniz taşlar: ", [f"{veri['sembol']}{idx+1}" for idx in tas_secenekleri])
                secim = int(input(f"Hangi taşı oynatmak istersiniz? (1-4): ")) - 1
                if secim in tas_secenekleri:
                    secilen_tas_indeks = secim
                    break
                else:
                    print(" Geçersiz seçim! Listelenen taşlardan birini seçin.")
            except ValueError:
                print(" Lütfen geçerli bir sayı girin.")

    # Taşı hareket ettir
    eski_konum = veri["taslar"][secilen_tas_indeks]
    if eski_konum == 0:  # Evden çıkış
        veri["taslar"][secilen_tas_indeks] = 1
        print(f" {veri['sembol']}{secilen_tas_indeks+1} taşı eve veda etti ve 1. kareden piste çıktı!")
    else:  # Pistte ilerleme
        veri["taslar"][secilen_tas_indeks] += zar
        print(f" {veri['sembol']}{secilen_tas_indeks+1} taşı {veri['taslar'][secilen_tas_indeks]}. kareye ilerledi.")

    # YEME KONTROLÜ
    yeni_konum = veri["taslar"][secilen_tas_indeks]
    if yeni_konum != HEDEF_KARE:  # Bitişteki taş yenemez
        for i in range(4):
            if rakip_veri["taslar"][i] == yeni_konum:
                print(f" OLAĞANDIŞI HAMLE! {su_anki_oyuncu} ({veri['sembol']}{secilen_tas_indeks+1}), {rakip_oyuncu}'nun {rakip_veri['sembol']}{i+1} taşını YEDİ!")
                rakip_veri["taslar"][i] = 0  # Rakip taşı eve gönder

def kazanma_kontrolu(oyuncu_ismi):
    """Oyuncunun 4 taşının birden 20. kareye ulaşıp ulaşmadığını kontrol eder."""
    return all(konum == HEDEF_KARE for konum in oyuncular[oyuncu_ismi]["taslar"])

def ana_dongu():
    """Oyunun ana akışını kontrol eden döngü."""
    sira = "Oyuncu A"
    
    while True:
        haritayi_ciz()
        rakip = "Oyuncu B" if sira == "Oyuncu A" else "Oyuncu A"
        
        hamle_yap(sira, rakip)
        
        if kazanma_kontrolu(sira):
            haritayi_ciz()
            print(f"\n MUHTEŞEM ZAFER! {sira} 4 taşının tamamını bitişe ulaştırarak oyunu KAZANDI! ")
            break
            
        sira = rakip

if __name__ == "__main__":
    ana_dongu()