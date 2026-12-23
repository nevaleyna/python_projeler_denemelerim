# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 22:04:23 2026

@author: PC
"""

kitap_listesi = []
kitap_sayaci = 1


def kitap_ekle():
    global kitap_sayaci
    ad = input("Kitabın adını giriniz: ").strip()
    yazar = input("Yazarını giriniz: ").strip()

    if not ad:
        print("Kitap adı boş bırakılamaz.")
        return

    yeni_kitap = {
        "id": kitap_sayaci,
        "ad": ad,
        "yazar": yazar if yazar else "Bilinmiyor",
        "okundu_mu": False,
    }
    kitap_listesi.append(yeni_kitap)
    kitap_sayaci += 1
    print(f"Kitap eklendi (ID: {yeni_kitap['id']}).")


def kitaplari_listele():
    print("--------- KİTAP LİSTESİ ---------")
    if not kitap_listesi:
        print("Henüz hiç kitap eklenmemiş.")
    else:
        for k in kitap_listesi:
            durum = "OKUNDU" if k["okundu_mu"] else "OKUNMADI"
            print(f"{k['id']} - [{durum}] {k['ad']} ({k['yazar']})")
    print("---------------------------------")


def kitap_okundu_isaretle():
    kitaplari_listele()
    if not kitap_listesi:
        return

    try:
        secilen_id = int(input("Okundu olarak işaretlenecek kitabın ID'si: "))
        for k in kitap_listesi:
            if k["id"] == secilen_id:
                k["okundu_mu"] = True
                print(f"'{k['ad']}' okundu olarak işaretlendi!")
                return
        print("Bu ID'ye sahip bir kitap bulunamadı.")
    except ValueError:
        print("Lütfen geçerli bir sayı girin.")


def kitap_sil():
    kitaplari_listele()
    if not kitap_listesi:
        return

    try:
        silinecek_id = int(input("Silinecek kitabın ID'si: "))
        for i, k in enumerate(kitap_listesi):
            if k["id"] == silinecek_id:
                silinen = kitap_listesi.pop(i)
                print(f"'{silinen['ad']}' listeden silindi.")
                return
        print("Bu ID'ye sahip bir kitap bulunamadı.")
    except ValueError:
        print("Lütfen geçerli bir sayı girin.")


def ana_menu():
    while True:
        print("\n1 - Kitap Ekle | 2 - Listele | 3 - Okundu Yap | 4 - Sil | 5 - Çıkış")
        secim = input("Seçiminiz: ").strip()

        if secim == "1":
            kitap_ekle()
        elif secim == "2":
            kitaplari_listele()
        elif secim == "3":
            kitap_okundu_isaretle()
        elif secim == "4":
            kitap_sil()
        elif secim == "5":
            print("Program sonlandırıldı.")
            break
        else:
            print("Geçersiz işlem.")


if __name__ == "__main__":
    ana_menu()