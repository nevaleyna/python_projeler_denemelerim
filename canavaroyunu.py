# -*- coding: utf-8 -*-
"""
Created on Fri May 15 15:29:50 2026

@author: PC
"""

import random
import time    

def karakter_secimi():
    """Oyuncunun can ve atak dengesine göre bir sınıf seçmesini sağlar."""
    while True:
        print("\n=== KARAKTERİNİ SEÇ ===")
        print("1. Savaşçı [Can: 120, Atak Gücü: 15-25]")
        print("2. Büyücü  [Can: 80,  Atak Gücü: 25-40]")
        secim = input("Seçiminiz (1 veya 2): ")

        if secim == "1":
            print("\n Bir Savaşçı seçtin! Dayanıklısın ama vuruşların dengeli.")
            return {"sinif": "Savaşçı", "can": 120, "maks_can": 120, "min_atak": 15, "maks_atak": 25, "altin": 20, "iksir": 1}
        elif secim == "2":
            print("\n Bir Büyücü seçtin! Canın az ama büyülerin ölümcül.")
            return {"sinif": "Büyücü", "can": 80, "maks_can": 80, "min_atak": 25, "maks_atak": 40, "altin": 20, "iksir": 1}
        else:
            print("Geçersiz seçim, lütfen tekrar deneyin.")

def canavar_yarat():
    """Karşımıza çıkacak rastgele bir canavar üretir."""
    canavar_turleri = [
        {"isim": "Minik Goblin", "can": 40, "min_atak": 5, "maks_atak": 12, "odul": 15},
        {"isim": "Kızgın Ork", "can": 70, "min_atak": 10, "maks_atak": 20, "odul": 30},
        {"isim": "Gölge Hayaleti", "can": 55, "min_atak": 12, "maks_atak": 25, "odul": 25}
    ]
   
    return random.choice(canavar_turleri).copy()

def market(oyuncu):
    """Oyuncunun altınlarıyla can iksiri alabileceği alan."""
    while True:
        print(f"\n--- KÖY MARKETİ --- (Altınınız: {oyuncu['altin']} | İksiriniz: {oyuncu['iksir']})")
        print("1. Can İksiri Satın Al (Fiyat: 15 Altın) [+50 Can Yeniler]")
        print("2. Marketten Çık ve Zindana Dön")
        secim = input("Seçiminiz: ")

        if secim == "1":
            if oyuncu["altin"] >= 15:
                oyuncu["altin"] -= 15
                oyuncu["iksir"] += 1
                print("🛒 Başarıyla 1 Can İksiri aldınız!")
            else:
                print(" Yetersiz altın! Canavar avlamalısınız.")
        elif secim == "2":
            print("Zindana geri dönülüyor...")
            break
        else:
            print("Geçersiz işlem!")

def savas_alani(oyuncu, canavar):
    """Sıra tabanlı savaş mekanizmasının döndüğü ana yer."""
    print(f"\n DİKKAT! Karşına bir {canavar['isim']} çıktı!")
    
    while oyuncu["can"] > 0 and canavar["can"] > 0:
        print(f"\n--- {oyuncu['sinif']} Canı: {oyuncu['can']}/{oyuncu['maks_can']} | {canavar['isim']} Canı: {canavar['can']} ---")
        print("Eylemler: [1] Saldır | [2] İksir Kullan")
        hamle = input("Hamleniz: ")

        
        if hamle == "1":
           
            hasar = random.randint(oyuncu["min_atak"], oyuncu["maks_atak"])
            
          
            if random.random() < 0.20:
                hasar = int(hasar * 1.5)
                print(f" KRİTİK VURUŞ! {canavar['isim']} düşmanına {hasar} hasar verdin!")
            else:
                print(f" {canavar['isim']} düşmanına {hasar} hasar verdin.")
            
            canavar["can"] -= hasar
            time.sleep(1) 
            
        elif hamle == "2":
            if oyuncu["iksir"] > 0:
                oyuncu["iksir"] -= 1
                oyuncu["can"] += 50
                if oyuncu["can"] > oyuncu["maks_can"]:
                    oyuncu["can"] = oyuncu["maks_can"] 
                print(f" İksir içtin! Güncel canın: {oyuncu['can']}")
            else:
                print(" Hiç iksiriniz kalmamış! Sıranızı boşa harcadınız.")
            time.sleep(1)
        else:
            print("Şaşkınlıktan hamle yapamadın ve sıranı kaybettin!")
            time.sleep(1)

        
        if canavar["can"] <= 0:
            print(f"\n Tebrikler! {canavar['isim']} öldürüldü.")
            print(f" {canavar['odul']} Altın kazandınız!")
            oyuncu["altin"] += canavar["odul"]
            return True

        
        print(f"\n {canavar['isim']} saldırıya geçiyor...")
        time.sleep(1)
        canavar_hasari = random.randint(canavar["min_atak"], canavar["maks_atak"])
        print(f" {canavar['isim']} sana {canavar_hasari} hasar verdi!")
        oyuncu["can"] -= canavar_hasari
        time.sleep(1)

        
        if oyuncu["can"] <= 0:
            print("\n Maalesef zindanın derinliklerinde can verdin... OYUN BİTTİ.")
            return False

def ana_oyun():
    """Oyunun ana menüsünü ve akışını yöneten fonksiyon."""
    print("====================================")
    print(" ZİNDAN SAVAŞÇISI RPG OYUNUNA HOŞ GELDİNİZ ⚔️")
    print("====================================")
    
    oyuncu = karakter_secimi()
    skor_canavar_sayisi = 0

    while oyuncu["can"] > 0:
        print(f"\n======= ANA MENÜ (Zindan Girişi) =======")
        print(f"Skorun: {skor_canavar_sayisi} Canavar | Altın: {oyuncu['altin']} | İksir: {oyuncu['iksir']}")
        print("1. Zindana Gir (Savaşı Başlat)")
        print("2. Köy Marketine Git")
        print("3. Oyundan Kaç (Çıkış)")
        
        secim = input("Ne yapmak istersin?: ")

        if secim == "1":
            canavar = canavar_yarat()
            hayatta_mi = savas_alani(oyuncu, canavar)
            if hayatta_mi:
                skor_canavar_sayisi += 1
        elif secim == "2":
            market(oyuncu)
        elif secim == "3":
            print(f"\n Zindandan kaçtın! Korkak ama canlı bir kahramansın.")
            print(f"Toplam Skorun: {skor_canavar_sayisi} Canavar yendin.")
            break
        else:
            print("Geçersiz bir yön seçtin!")

if __name__ == "__main__":
    ana_oyun()