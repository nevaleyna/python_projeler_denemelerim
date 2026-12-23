# -*- coding: utf-8 -*-
"""
Created on Mon May 18 09:10:21 2026

@author: PC
"""

import json      
import os       
from datetime import datetime  # İşlemlere otomatik tarih/saat eklemek için


FINANS_VERISI = {"gelirler": [], "giderler": []}
DOSYA_ADI = "finans_raporu.json"

def verileri_yukle():
    """Program açıldığında JSON dosyasındaki finansal verileri yükler."""
    global FINANS_VERISI
    if os.path.exists(DOSYA_ADI):
        try:
            with open(DOSYA_ADI, "r", encoding="utf-8") as dosya:
                FINANS_VERISI = json.load(dosya)
        except Exception as e:
            print(f" Dosya okunurken hata oluştu, sistem sıfırlandı: {e}")
            FINANS_VERISI = {"gelirler": [], "giderler": []}
    else:
        FINANS_VERISI = {"gelirler": [], "giderler": []}

def verileri_kaydet():
    """Güncel gelir/gider listelerini anlık olarak JSON dosyasına yazar."""
    try:
        with open(DOSYA_ADI, "w", encoding="utf-8") as dosya:
            json.dump(FINANS_VERISI, dosya, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f" Kayıt yapılırken bir hata oluştu: {e}")

def bakiye_hesapla():
    """Toplam gelir ve gideri hesaplayıp net bakiyeyi döndürür."""
    toplam_gelir = sum(islem["miktar"] for islem in FINANS_VERISI["gelirler"])
    toplam_gider = sum(islem["miktar"] for islem in FINANS_VERISI["giderler"])
    net_bakiye = toplam_gelir - total_gider = toplam_gider
    return toplam_gelir, toplam_gider, net_bakiye

def gelir_ekle():
    """Sisteme yeni bir gelir kalemi ekler."""
    print("\n---  YENİ GELİR EKLE ---")
    print("Kategoriler: [1] Maaş | [2] Burs | [3] Diğer")
    kat_secim = input("Kategori Seçin (1-3): ").strip()
    
    kategori = "Diğer"
    if kat_secim == "1": kategori = "Maaş"
    elif kat_secim == "2": kategori = "Burs"

    try:
        miktar = float(input("Gelir Miktarını Girin (TL): "))
        if miktar <= 0:
            print(" Miktar sıfırdan büyük olmalıdır!")
            return
    except ValueError:
        print(" Geçersiz miktar girdiniz!")
        return

    # Otomatik tarih oluşturma ve metne çevirme (Format: Gün-Ay-Yıl Saat:Dakika)
    su_an = datetime.now().strftime("%d-%m-%Y %H:%M")

    yeni_gelir = {
        "kategori": kategori,
        "miktar": miktar,
        "tarih": su_an
    }

    FINANS_VERISI["gelirler"].append(yeni_gelir)
    verileri_kaydet()
    print(f" {miktar} TL değerindeki {kategori} geliri başarıyla kaydedildi.")

def gider_ekle():
    """Kasa bakiyesini kontrol ederek yeni bir gider kalemi ekler."""
    print("\n---  YENİ GIDER EKLE ---")
    _, _, mevcut_bakiye = bakiye_hesapla()

    print(f"Güncel Kullanılabilir Bakiyeniz: {mevcut_bakiye} TL")
    print("Kategoriler: [1] Mutfak | [2] Fatura | [3] Eğlence | [4] Diğer")
    kat_secim = input("Kategori Seçin (1-4): ").strip()
    
    kategori = "Diğer"
    if kat_secim == "1": kategori = "Mutfak"
    elif kat_secim == "2": kategori = "Fatura"
    elif kat_secim == "3": kategori = "Eğlence"

    try:
        miktar = float(input("Gider Miktarını Girin (TL): "))
        if miktar <= 0:
            print(" Miktar sıfırdan büyük olmalıdır!")
            return
        # Kısıtlama Kontrolü: Kasada yeterli para var mı?
        if miktar > mevcut_bakiye:
            print(f" İşlem Reddedildi! Yetersiz Bakiye. En fazla {mevcut_bakiye} TL harcayabilirsiniz.")
            return
    except ValueError:
        print(" Geçersiz miktar girdiniz!")
        return

    su_an = datetime.now().strftime("%d-%m-%Y %H:%M")

    yeni_gider = {
        "kategori": kategori,
        "miktar": miktar,
        "tarih": su_an
    }

    FINANS_VERISI["giderler"].append(yeni_gider)
    verileri_kaydet()
    print(f" {miktar} TL değerindeki {kategori} gideri başarıyla kaydedildi.")

def ozet_rapor_goster():
    """Tüm gelir-gider geçmişini ve finansal durumu listeler."""
    toplam_gelir, toplam_gider, net_bakiye = bakiye_hesapla()

    print("\n========================= FİNANSAL ÖZET RAPORU =========================")
    print(f" Toplam Gelir: {toplam_gelir} TL |  Toplam Gider: {toplam_gider} TL")
    print(f" NET KASA BAKİYESİ: {net_bakiye} TL")
    print("------------------------------------------------------------------------")
    
    print("\n[GELİR GEÇMİŞİ]")
    if not FINANS_VERISI["gelirler"]:
        print("Kayıtlı gelir bulunmuyor.")
    for g in FINANS_VERISI["gelirler"]:
        print(f" {g['tarih']} | Kategori: {g['kategori']} | Miktar: +{g['miktar']} TL")

    print("\n[GİDER GEÇMİŞİ]")
    if not FINANS_VERISI["giderler"]:
        print("Kayıtlı gider bulunmuyor.")
    for gd in FINANS_VERISI["giderler"]:
        print(f" {gd['tarih']} | Kategori: {gd['kategori']} | Miktar: -{gd['miktar']} TL")
    print("========================================================================")

def ana_menu():
    """Kullanıcı yönetim döngüsü."""
    verileri_yukle()
    
    while True:
        _, _, bakiye = bakiye_hesapla()
        print(f"\n KİŞİSEL FİNANS YÖNETİCİSİ (Anlık Kasa: {bakiye} TL)")
        print("1. Gelir Ekle (+)")
        print("2. Gider Ekle (-)")
        print("3. Finansal Özet Raporu Göster")
        print("4. Çıkış")
        
        secim = input("Seçiminiz (1-4): ").strip()
        
        if secim == "1":
            gelir_ekle()
        elif secim == "2":
            gider_ekle()
        elif secim == "3":
            ozet_rapor_goster()
        elif secim == "4":
            print(" Finans verileriniz güvende! Programdan çıkılıyor.")
            break
        else:
            print(" Geçersiz seçim! Lütfen menüdeki rakamlardan birini girin.")

if __name__ == "__main__":
    ana_menu()