# -*- coding: utf-8 -*-
"""
Created on Mon May 18 12:07:16 2026

@author: PC
"""

import random  # İlk nesilde hücreleri rastgele canlandırmak için
import time    # Hücrelerin evrim hızını (bekleme süresini) ayarlamak için
import os      # Ekranı her adımda temizleyip animasyon hissi yaratmak için

# 1. AYARLANABİLİR PARAMETRELER
SATIR_SAYISI = 20
SUTUN_SAYISI = 20
BEKLEME_SURESI = 0.2  # Her nesil arasındaki saniye (hız ayarı)

def dunyayi_olustur():
    """Rastgele canlı (#) ve ölü (.) hücrelerden oluşan ilk matrisi üretir."""
    dunya = []
    for _ in range(SATIR_SAYISI):
        satir = []
        for _ in range(SUTUN_SAYISI):
            # %25 şansla canlı (#), %75 şansla ölü (.) hücre yerleştir
            if random.random() < 0.25:
                satir.append("#")
            else:
                satir.append(".")
        dunya.append(satir)
    return dunya

def dunyayi_ciz(dunya):
    """Mevcut haritayı konsol ekranına temiz bir şekilde basar."""
    # Ekranı temizleme komutu (Windows için 'cls', Mac/Linux için 'clear')
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print("-" * (SUTUN_SAYISI + 2))
    for satir in dunya:
        # Satırdaki elemanları yan yana birleştirerek yazdırır
        print("|" + "".join(satir) + "|")
    print("-" * (SUTUN_SAYISI + 2))
    print("Simülasyonu durdurmak için terminalde Ctrl+C tuşlarına basın.")

def komsu_say(dunya, r, c):
    """Belirli bir (r, c) koordinatındaki hücrenin etrafındaki canlı komşu sayısını bulur."""
    canli_komsu = 0
    # -1, 0, 1 yönlerindeki komşuları tarar
    for i in [-1, 0, 1]:
        for j in [-1, 0, 1]:
            if i == 0 and j == 0:
                continue  # Hücrenin kendisini komşu olarak saymıyoruz
            
            
            komsu_r = (r + i) % SATIR_SAYISI
            komsu_c = (c + j) % SUTUN_SAYISI
            
            if dunya[komsu_r][komsu_c] == "#":
                canli_komsu += 1
    return canli_komsu

def sonraki_nesil(dunya):
    """Game of Life kurallarını uygulayarak yepyeni bir dünya nesli hesaplar."""
    # Eski haritayı bozmamak için aynı boyutta boş bir yeni harita açıyoruz
    yeni_dunya = [["." for _ in range(SUTUN_SAYISI)] for _ in range(SATIR_SAYISI)]

    for r in range(SATIR_SAYISI):
        for c in range(SUTUN_SAYISI):
            komsular = komsu_say(dunya, r, c)
            mevcut_durum = dunya[r][c]

            # KURAL 1: Canlı hücre, 2 veya 3 canlı komşusu varsa YAŞAMAYA DEVAM EDER
            if mevcut_durum == "#" and (komsular == 2 or komsular == 3):
                yeni_dunya[r][c] = "#"
            # KURAL 2: Ölü hücre, tam olarak 3 canlı komşusu varsa YENİDEN DOĞAR
            elif mevcut_durum == "." and komsular == 3:
                yeni_dunya[r][c] = "#"
            # KURAL 3: Diğer tüm durumlarda hücre ölür (Yalnızlık veya Aşırı Kalabalık)
            else:
                yeni_dunya[r][c] = "."
                
    return yeni_dunya

def simulasyon_baslat():
    """Ana döngüyü çalıştıran fonksiyon."""
    guncel_dunya = dunyayi_olustur()
    
    # Sonsuz döngü ile hücrelerin evrimini sürekli akıtıyoruz
    while True:
        dunyayi_ciz(guncel_dunya)
        guncel_dunya = sonraki_nesil(guncel_dunya)
        time.sleep(BEKLEME_SURESI)

if __name__ == "__main__":
    try:
        simulasyon_baslat()
    except KeyboardInterrupt:
        print("\nSimülasyon kullanıcı tarafından sonlandırıldı. İyi günler!")