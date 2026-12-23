# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 21:44:34 2026

@author: PC
"""

import random

# 1) Excel'deki gozlem listeleri (saniye)
gelis_gozlemleri = [
    9.07, 4.15, 6.13, 1.95, 7.27, 2.8, 7.05, 9.54, 27.13, 1.91,
    13.03, 13.06, 6.92, 4.43, 2.33, 16.37, 11.24, 4.25, 2.56, 4.31,
    2.18, 7.32, 2.85, 8.24, 24.26, 3.72, 6.91, 10.08, 9.41
]

servis_gozlemleri = [
    12.99, 73.9, 53.43, 21.09, 23.47, 49.74, 36.0, 9.99, 36.68, 20.52,
    87.56, 35.71, 22.29, 1.79, 42.86, 35.04, 53.6, 82.29, 0.79, 9.52,
    40.56, 48.63, 18.37, 32.95, 66.71, 25.3, 27.86, 34.48, 42.35
]

# 2) Temel parametreler
gelis_ort = 7.94724137931034
servis_ort = 36.0851724137933
max_ogrenci = 1200
acik_sure = 120 * 60       # 11.30 - 13.30 arasi = 7200 saniye
tekrar_sayisi = 100
tohum = 42


def erlang_suresi(rng, ortalama, asama):
    # Erlang-k: 'asama' tane ustel surenin toplami
    toplam = 0.0
    hiz = asama / ortalama
    for _ in range(asama):
        toplam += rng.expovariate(hiz)
    return toplam


def gun_simulasyonu(rng, mod="erlang"):
    # mod secenekleri: "erlang" (E2 / E3 / 1) veya "gozlem" (Excel listelerinden secim)
    kuyruk = []          # Kuyrukta bekleyen ogrencilerin gelis zamanlari
    servis_musait = 0.0 # Tek servis noktasinin bosa cikacagi an

    gelis_zamani = 0.0
    ogrenci_sayisi = 0
    toplam_bekleme = 0.0
    toplam_sistem = 0.0
    toplam_servis = 0.0
    son_bitis = 0.0

    while ogrenci_sayisi < max_ogrenci:
        if mod == "erlang":
            ara_gelis = erlang_suresi(rng, gelis_ort, 2) # E2 gelis
        else:
            ara_gelis = rng.choice(gelis_gozlemleri)

        gelis_zamani += ara_gelis
        if gelis_zamani > acik_sure:
            break

        kuyruk.append(gelis_zamani)

        # Servis noktasi bosaldikca ve kuyrukta bekleyen varsa isleme al
        while len(kuyruk) > 0 and servis_musait <= gelis_zamani:
            siradaki_gelis = kuyruk.pop(0)
            baslama = max(siradaki_gelis, servis_musait)

            if mod == "erlang":
                servis_suresi = erlang_suresi(rng, servis_ort, 3) # E3 servis
            else:
                servis_suresi = rng.choice(servis_gozlemleri)

            bitis = baslama + servis_suresi
            servis_musait = bitis
            son_bitis = bitis

            ogrenci_sayisi += 1
            toplam_bekleme += (baslama - siradaki_gelis)
            toplam_sistem += (bitis - siradaki_gelis)
            toplam_servis += servis_suresi

    # Kapi kapandiktan sonra iceride kalan kuyrugu da bitirelim
    while len(kuyruk) > 0:
        siradaki_gelis = kuyruk.pop(0)
        baslama = max(siradaki_gelis, servis_musait)

        if mod == "erlang":
            servis_suresi = erlang_suresi(rng, servis_ort, 3)
        else:
            servis_suresi = rng.choice(servis_gozlemleri)

        bitis = baslama + servis_suresi
        servis_musait = bitis
        son_bitis = bitis

        ogrenci_sayisi += 1
        toplam_bekleme += (baslama - siradaki_gelis)
        toplam_sistem += (bitis - siradaki_gelis)
        toplam_servis += servis_suresi

    if ogrenci_sayisi == 0 or son_bitis == 0:
        return [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]

    wq_dk = (toplam_bekleme / ogrenci_sayisi) / 60
    w_dk = (toplam_sistem / ogrenci_sayisi) / 60
    lq = toplam_bekleme / son_bitis
    l = toplam_sistem / son_bitis
    doluluk_yuzde = (toplam_servis / son_bitis) * 100
    cikis_dk = son_bitis / 60

    return [ogrenci_sayisi, wq_dk, w_dk, lq, l, doluluk_yuzde, cikis_dk]


def simulasyonu_calistir(mod):
    rng = random.Random(tohum)
    toplamlar = [0.0] * 7

    for _ in range(tekrar_sayisi):
        sonuc = gun_simulasyonu(rng, mod=mod)
        for i in range(7):
            toplamlar[i] += sonuc[i]

    ortalamalar = []
    for i in range(7):
        ortalamalar.append(toplamlar[i] / tekrar_sayisi)

    return ortalamalar


metrik_adlari = [
    "Ogrenci sayisi",
    "Bekleme Wq (saniye)",
    "Sistemde kalma W (saniye)",
    "Kuyruk Lq (kisi)",
    "Sistem L (kisi)",
    "Servis doluluk (%)",
    "Son cikis (saniye)"
]

erlang_ort = simulasyonu_calistir("erlang")
gozlem_ort = simulasyonu_calistir("gozlem")

print(f"{'Metrik':<24} {'E2/E3/1 (Erlang)':>18} {'Gozlem (Choice)':>18}")
print("-" * 62)
for i in range(7):
    print(f"{metrik_adlari[i]:<24} {erlang_ort[i]:>18.2f} {gozlem_ort[i]:>18.2f}")