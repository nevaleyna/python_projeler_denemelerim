# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 20:34:44 2026

@author: PC
"""

import math  # Üstel ATC skoru hesabında math.exp kullanmak için standart kütüphaneyi içe aktarıyoruz.

# ==============================================================================
# 1. TEMEL TANIMLAR VE VERİLER
# ==============================================================================
# p_j (islem_suresi)      : İşin kesintisiz tamamlanma süresi (dk)
# w_j (oncelik_agirligi)  : 1-5 arası önem puanı (5 en yüksek)
# r_j (hazir_olma_zamani) : İşin sisteme düştüğü an (dk)
# l_j (en_gec_baslama)    : Gecikmeli sayılmamak için başlanması gereken son an (dk)
# d_j (teslim_tarihi)     : d_j = l_j + p_j (dk)
# H   (zaman_ufku)        : Çizelge bitişinin aşmaması gereken üst sınır (dk)
# M   (big_m_sabiti)      : MILP sıralama kısıtında kullanılan sabit (M = H)

teknik_ekipler = ["E1", "E2", "E3", "E4"]  # Paralel çalışacak 4 teknik ekibi tanımlıyoruz.
beceri_listesi = ["Elektrik", "Mekanik", "Otomasyon", "Hidrolik", "Yazilim"]  # İş ve ekip beceri alanlarını listeliyoruz.

ekip_becerileri = {  # Her ekibin hangi beceriye sahip olduğunu 1/0 matrisiyle tutuyoruz.
    "E1": {"Elektrik": 1, "Mekanik": 1, "Otomasyon": 0, "Hidrolik": 0, "Yazilim": 0},
    "E2": {"Elektrik": 0, "Mekanik": 1, "Otomasyon": 1, "Hidrolik": 0, "Yazilim": 1},
    "E3": {"Elektrik": 1, "Mekanik": 0, "Otomasyon": 1, "Hidrolik": 1, "Yazilim": 0},
    "E4": {"Elektrik": 0, "Mekanik": 1, "Otomasyon": 0, "Hidrolik": 1, "Yazilim": 1},
}

senaryo_1_isler = [  # Normal gün (8 iş: J01-J08) iş emirlerini ve parametrelerini tanımlıyoruz.
    {"id": "J01", "islem_suresi": 40, "oncelik_agirligi": 5, "hazir_olma_zamani": 0,  "en_gec_baslama": 60,  "teslim_tarihi": 100, "gereken_beceriler": {"Elektrik": 1, "Mekanik": 0, "Otomasyon": 0, "Hidrolik": 0, "Yazilim": 0}, "uygun_ekipler": ["E1", "E3"]},
    {"id": "J02", "islem_suresi": 25, "oncelik_agirligi": 3, "hazir_olma_zamani": 60, "en_gec_baslama": 110, "teslim_tarihi": 135, "gereken_beceriler": {"Elektrik": 0, "Mekanik": 1, "Otomasyon": 0, "Hidrolik": 0, "Yazilim": 0}, "uygun_ekipler": ["E1", "E2", "E4"]},
    {"id": "J03", "islem_suresi": 60, "oncelik_agirligi": 4, "hazir_olma_zamani": 40, "en_gec_baslama": 80,  "teslim_tarihi": 140, "gereken_beceriler": {"Elektrik": 0, "Mekanik": 0, "Otomasyon": 1, "Hidrolik": 0, "Yazilim": 0}, "uygun_ekipler": ["E2", "E3"]},
    {"id": "J04", "islem_suresi": 35, "oncelik_agirligi": 2, "hazir_olma_zamani": 45, "en_gec_baslama": 105, "teslim_tarihi": 140, "gereken_beceriler": {"Elektrik": 0, "Mekanik": 1, "Otomasyon": 0, "Hidrolik": 1, "Yazilim": 0}, "uygun_ekipler": ["E4"]},
    {"id": "J05", "islem_suresi": 50, "oncelik_agirligi": 5, "hazir_olma_zamani": 40, "en_gec_baslama": 90,  "teslim_tarihi": 140, "gereken_beceriler": {"Elektrik": 1, "Mekanik": 0, "Otomasyon": 1, "Hidrolik": 0, "Yazilim": 0}, "uygun_ekipler": ["E3"]},
    {"id": "J06", "islem_suresi": 30, "oncelik_agirligi": 3, "hazir_olma_zamani": 45, "en_gec_baslama": 95,  "teslim_tarihi": 125, "gereken_beceriler": {"Elektrik": 0, "Mekanik": 0, "Otomasyon": 0, "Hidrolik": 1, "Yazilim": 0}, "uygun_ekipler": ["E3", "E4"]},
    {"id": "J07", "islem_suresi": 45, "oncelik_agirligi": 4, "hazir_olma_zamani": 35, "en_gec_baslama": 105, "teslim_tarihi": 150, "gereken_beceriler": {"Elektrik": 0, "Mekanik": 1, "Otomasyon": 0, "Hidrolik": 0, "Yazilim": 1}, "uygun_ekipler": ["E2", "E4"]},
    {"id": "J08", "islem_suresi": 20, "oncelik_agirligi": 1, "hazir_olma_zamani": 10, "en_gec_baslama": 50,  "teslim_tarihi": 70,  "gereken_beceriler": {"Elektrik": 0, "Mekanik": 0, "Otomasyon": 0, "Hidrolik": 0, "Yazilim": 1}, "uygun_ekipler": ["E2", "E4"]},
]

senaryo_2_ek_isler = [  # Yoğun gün için eklenecek 7 yeni iş emrini (J09-J15) tanımlıyoruz.
    {"id": "J09", "islem_suresi": 40, "oncelik_agirligi": 1, "hazir_olma_zamani": 20, "en_gec_baslama": 65,  "teslim_tarihi": 105, "gereken_beceriler": {"Elektrik": 0, "Mekanik": 0, "Otomasyon": 0, "Hidrolik": 1, "Yazilim": 0}, "uygun_ekipler": ["E3", "E4"]},
    {"id": "J10", "islem_suresi": 50, "oncelik_agirligi": 4, "hazir_olma_zamani": 40, "en_gec_baslama": 110, "teslim_tarihi": 160, "gereken_beceriler": {"Elektrik": 0, "Mekanik": 1, "Otomasyon": 0, "Hidrolik": 1, "Yazilim": 0}, "uygun_ekipler": ["E4"]},
    {"id": "J11", "islem_suresi": 30, "oncelik_agirligi": 4, "hazir_olma_zamani": 5,  "en_gec_baslama": 45,  "teslim_tarihi": 75,  "gereken_beceriler": {"Elektrik": 0, "Mekanik": 0, "Otomasyon": 0, "Hidrolik": 1, "Yazilim": 0}, "uygun_ekipler": ["E3", "E4"]},
    {"id": "J12", "islem_suresi": 30, "oncelik_agirligi": 2, "hazir_olma_zamani": 40, "en_gec_baslama": 85,  "teslim_tarihi": 115, "gereken_beceriler": {"Elektrik": 1, "Mekanik": 0, "Otomasyon": 0, "Hidrolik": 0, "Yazilim": 0}, "uygun_ekipler": ["E1", "E3"]},
    {"id": "J13", "islem_suresi": 30, "oncelik_agirligi": 2, "hazir_olma_zamani": 10, "en_gec_baslama": 60,  "teslim_tarihi": 90,  "gereken_beceriler": {"Elektrik": 0, "Mekanik": 1, "Otomasyon": 0, "Hidrolik": 1, "Yazilim": 0}, "uygun_ekipler": ["E4"]},
    {"id": "J14", "islem_suresi": 40, "oncelik_agirligi": 4, "hazir_olma_zamani": 30, "en_gec_baslama": 80,  "teslim_tarihi": 120, "gereken_beceriler": {"Elektrik": 1, "Mekanik": 0, "Otomasyon": 1, "Hidrolik": 0, "Yazilim": 0}, "uygun_ekipler": ["E3"]},
    {"id": "J15", "islem_suresi": 35, "oncelik_agirligi": 1, "hazir_olma_zamani": 15, "en_gec_baslama": 75,  "teslim_tarihi": 110, "gereken_beceriler": {"Elektrik": 0, "Mekanik": 1, "Otomasyon": 0, "Hidrolik": 0, "Yazilim": 1}, "uygun_ekipler": ["E1", "E2", "E4"]},
]

senaryo_2_isler = senaryo_1_isler + senaryo_2_ek_isler  # Senaryo 2'yi (15 iş) ilk 8 iş + ek 7 iş olarak birleştiriyoruz.

# ==============================================================================
# 2. H (ZAMAN UFKU) VE M (BIG-M) FONKSİYONLARI
# ==============================================================================
def big_m_hesapla(isler):
    """H = max(r_j) + sum(p_j) ve M = H formülüyle zaman ufku ile Big-M sabitini hesaplar."""
    en_gec_hazir_olma = max(is_emri["hazir_olma_zamani"] for is_emri in isler)  # En geç sisteme düşen işi buluyoruz.
    toplam_islem_suresi = sum(is_emri["islem_suresi"] for is_emri in isler)  # Tüm iş sürelerini topluyoruz.
    zaman_ufku = en_gec_hazir_olma + toplam_islem_suresi  # Üst sınır H'yi elde ediyoruz.
    big_m_sabiti = zaman_ufku  # Modeldeki M = H eşitliğini uyguluyoruz.
    return zaman_ufku, big_m_sabiti  # İki değeri birlikte döndürüyoruz.

def big_m_kisitlarini_dogrula(cizelge, zaman_ufku, big_m_sabiti):
    """Çizelgenin zaman ufku (C_j <= H) ve ekip içi çakışmasızlık/Big-M koşullarını denetler."""
    ihlal_sayisi = 0  # Kısıt ihlali sayacını sıfırdan başlatıyoruz.
    ekip_bazli_cizelge = {}  # İşleri ekiplere göre gruplamak için sözlük açıyoruz.

    for satir in cizelge:  # Her atanmış işin bitiş zamanını ve ekip grubunu kaydediyoruz.
        if satir["bitis_zamani"] > zaman_ufku:  # C_j <= H sınırı aşılmışsa ihlal sayıyoruz.
            ihlal_sayisi += 1
        ekip_bazli_cizelge.setdefault(satir["ekip"], []).append(satir)

    for ekip_adi, ekip_isleri in ekip_bazli_cizelge.items():  # Her ekibin kendi iş çiftlerini kontrol ediyoruz.
        for ilk_indeks in range(len(ekip_isleri)):
            for ikinci_indeks in range(ilk_indeks + 1, len(ekip_isleri)):
                ilk_is = ekip_isleri[ilk_indeks]
                ikinci_is = ekip_isleri[ikinci_indeks]

                if ilk_is["bitis_zamani"] <= ikinci_is["baslangic_zamani"]:  # İlk iş ikinciden önce bitiyorsa sıralama aktif olur.
                    siralama_degiskeni = 1
                    kosul_saglandi = ikinci_is["baslangic_zamani"] >= (
                        ilk_is["bitis_zamani"] - big_m_sabiti * (1 - siralama_degiskeni)
                    )
                elif ikinci_is["bitis_zamani"] <= ilk_is["baslangic_zamani"]:  # İkinci iş ilkinden önce bitiyorsa ters yön aktif olur.
                    siralama_degiskeni = 1
                    kosul_saglandi = ilk_is["baslangic_zamani"] >= (
                        ikinci_is["bitis_zamani"] - big_m_sabiti * (1 - siralama_degiskeni)
                    )
                else:  # İki iş aynı ekipte zaman olarak örtüşüyorsa çakışma vardır.
                    kosul_saglandi = False

                if not kosul_saglandi:  # Koşul sağlanmadıysa ihlal sayacını artırıyoruz.
                    ihlal_sayisi += 1

    return ihlal_sayisi == 0, ihlal_sayisi  # Uygunluk durumunu ve toplam ihlal sayısını döndürüyoruz.


# ==============================================================================
# 3. UYGUNLUK, ATC SKORU VE ÇİZELGELEME
# ==============================================================================
def ekip_ise_uygun_mu(ekip_adi, is_emri, beceriler):
    """Ekibin, işin gerektirdiği tüm becerilere sahip olup olmadığını kontrol eder."""
    for beceri in beceriler:  # Gerekli (1) olup ekipte bulunmayan (0) beceri varsa False döner.
        if is_emri["gereken_beceriler"][beceri] == 1 and ekip_becerileri[ekip_adi][beceri] == 0:
            return False
    return True  # Tüm zorunlu beceriler mevcutsa ekip uygundur.

def atc_skoru_hesapla(is_emri, su_anki_zaman, ortalama_islem_suresi, bakis_katsayisi=2.0):
    """ATC öncelik skorunu (w_j / p_j) * exp(-kalan_bos_pay / (k * p_ort)) olarak hesaplar."""
    islem_suresi = is_emri["islem_suresi"]  # İşin işlem süresini alıyoruz.
    oncelik_agirligi = is_emri["oncelik_agirligi"]  # İşin önem puanını alıyoruz.
    teslim_tarihi = is_emri["teslim_tarihi"]  # İşin teslim tarihini alıyoruz.

    en_gec_baslama = teslim_tarihi - islem_suresi  # Gecikmesiz başlanabilecek son anı buluyoruz.
    kalan_bos_pay = max(0, en_gec_baslama - su_anki_zaman)  # Negatif olmaması için sıfırla sınırlıyoruz.

    agirlik_sure_orani = oncelik_agirligi / islem_suresi  # Birim süre başına ağırlık oranını hesaplıyoruz.
    ustel_carpan = math.exp(-kalan_bos_pay / (bakis_katsayisi * ortalama_islem_suresi))  # Boş pay azaldıkça 1'e yaklaşan çarpan.
    return agirlik_sure_orani * ustel_carpan  # Nihai ATC skorunu döndürüyoruz.

def cizelge_olustur(isler, ekipler, kural="EDD", bakis_katsayisi=2.0, big_m_sabiti=None):
    """Olay tabanlı dağıtım ile EDD veya ATC kuralına göre iş-ekip çizelgesi üretir."""
    su_anki_zaman = 0  # Simülasyon saatini 0'dan başlatıyoruz.
    ekip_musait_zaman = {ekip_adi: 0 for ekip_adi in ekipler}  # Her ekibin boşalacağı zamanı tutuyoruz.
    ekip_calisma_suresi = {ekip_adi: 0 for ekip_adi in ekipler}  # Yük dengeleme için toplam çalışma süresini tutuyoruz.

    atanmamis_isler = [is_emri.copy() for is_emri in isler]  # Orijinal listeyi bozmamak için kopya alıyoruz.
    ortalama_islem_suresi = sum(is_emri["islem_suresi"] for is_emri in atanmamis_isler) / len(atanmamis_isler)  # Ortalama p_j.

    zaman_ufku, varsayilan_big_m = big_m_hesapla(atanmamis_isler)  # Senaryo için H ve varsayılan M'yi hesaplıyoruz.
    aktif_big_m = varsayilan_big_m if big_m_sabiti is None else big_m_sabiti  # Dışarıdan M verildiyse onu kullanıyoruz.
    cizelge = []  # Atanan iş kayıtlarını toplayacağımız liste.

    while len(atanmamis_isler) > 0:  # Tüm işler çizelgelenene kadar döngüyü sürdürüyoruz.
        musait_ekipler = [ekip_adi for ekip_adi in ekipler if ekip_musait_zaman[ekip_adi] <= su_anki_zaman]  # Boşta ekipler.

        aday_isler = []  # Hazır olmuş ve en az bir müsait uygun ekibi bulunan işleri topluyoruz.
        for is_emri in atanmamis_isler:
            if is_emri["hazir_olma_zamani"] <= su_anki_zaman:
                uygun_musait_ekipler = [
                    ekip_adi for ekip_adi in musait_ekipler
                    if ekip_ise_uygun_mu(ekip_adi, is_emri, beceri_listesi)
                ]
                if len(uygun_musait_ekipler) > 0:
                    aday_isler.append(is_emri)

        if len(aday_isler) > 0:  # Uygun aday iş varsa seçilen kurala göre en öncelikli işi alıyoruz.
            if kural == "EDD":
                secilen_is = min(
                    aday_isler,
                    key=lambda is_emri: (is_emri["teslim_tarihi"], -is_emri["oncelik_agirligi"], is_emri["id"])
                )
            elif kural == "ATC":
                secilen_is = max(
                    aday_isler,
                    key=lambda is_emri: (
                        atc_skoru_hesapla(is_emri, su_anki_zaman, ortalama_islem_suresi, bakis_katsayisi),
                        -is_emri["teslim_tarihi"]
                    )
                )
            else:
                raise ValueError("Kural 'EDD' veya 'ATC' olmalıdır.")

            uygun_musait_ekipler = [  # Seçilen işi yapabilecek müsait ekipleri filtreliyoruz.
                ekip_adi for ekip_adi in musait_ekipler
                if ekip_ise_uygun_mu(ekip_adi, secilen_is, beceri_listesi)
            ]
            secilen_ekip = min(  # En az çalışmış ekibe atayarak yükü dengeliyoruz.
                uygun_musait_ekipler,
                key=lambda ekip_adi: (ekip_calisma_suresi[ekip_adi], ekip_adi)
            )

            baslangic_zamani = su_anki_zaman  # İşin başlama anı.
            bitis_zamani = baslangic_zamani + secilen_is["islem_suresi"]  # Kesintisiz bitiş anı.
            gecikme = max(0, bitis_zamani - secilen_is["teslim_tarihi"])  # T_j = max(0, C_j - d_j).
            agirlikli_gecikme = secilen_is["oncelik_agirligi"] * gecikme  # w_j * T_j.

            ekip_musait_zaman[secilen_ekip] = bitis_zamani  # Ekibin yeni müsait olma zamanını güncelliyoruz.
            ekip_calisma_suresi[secilen_ekip] += secilen_is["islem_suresi"]  # Ekibin toplam iş yükünü artırıyoruz.
            atanmamis_isler.remove(secilen_is)  # Atanan işi bekleyen listeden çıkarıyoruz.

            cizelge.append({  # Raporlama ve doğrulama için satırı kaydediyoruz.
                "ekip": secilen_ekip,
                "is_id": secilen_is["id"],
                "baslangic_zamani": baslangic_zamani,
                "bitis_zamani": bitis_zamani,
                "teslim_tarihi": secilen_is["teslim_tarihi"],
                "gecikme": gecikme,
                "oncelik_agirligi": secilen_is["oncelik_agirligi"],
                "agirlikli_gecikme": agirlikli_gecikme,
            })
        else:  # Şu an atama yapılamıyorsa bir sonraki iş gelişine veya ekip boşalmasına atlıyoruz.
            sonraki_olaylar = [
                is_emri["hazir_olma_zamani"] for is_emri in atanmamis_isler if is_emri["hazir_olma_zamani"] > su_anki_zaman
            ] + [
                ekip_musait_zaman[ekip_adi] for ekip_adi in ekipler if ekip_musait_zaman[ekip_adi] > su_anki_zaman
            ]
            su_anki_zaman = min(sonraki_olaylar)

    toplam_gecikme = sum(satir["gecikme"] for satir in cizelge)  # Toplam gecikme süresi (Σ T_j).
    toplam_agirlikli_gecikme = sum(satir["agirlikli_gecikme"] for satir in cizelge)  # Amaç fonksiyonu değeri (Σ w_j T_j).
    geciken_is_sayisi = sum(1 for satir in cizelge if satir["gecikme"] > 0)  # Geciken iş adedi.
    makespan = max(satir["bitis_zamani"] for satir in cizelge)  # Son işin bitiş zamanı (C_max).
    ekip_kullanim_yuzdesi = {  # Ekiplerin makespan içindeki kullanım yüzdeleri.
        ekip_adi: round((ekip_calisma_suresi[ekip_adi] / makespan) * 100, 1)
        for ekip_adi in ekipler
    }
    big_m_uygun, ihlal_sayisi = big_m_kisitlarini_dogrula(cizelge, zaman_ufku, aktif_big_m)  # Big-M/ufuk kontrolü.

    return {  # Tüm metrikleri ve çizelgeyi sözlük olarak döndürüyoruz.
        "cizelge": cizelge,
        "toplam_gecikme": toplam_gecikme,
        "toplam_agirlikli_gecikme": toplam_agirlikli_gecikme,
        "geciken_is_sayisi": geciken_is_sayisi,
        "makespan": makespan,
        "ekip_calisma_suresi": ekip_calisma_suresi,
        "ekip_kullanim_yuzdesi": ekip_kullanim_yuzdesi,
        "zaman_ufku": zaman_ufku,
        "big_m_sabiti": aktif_big_m,
        "big_m_uygun": big_m_uygun,
        "big_m_ihlal": ihlal_sayisi,
    }

# ==============================================================================
# 4. RAPORLAMA VE KARŞILAŞTIRMA TABLOSU
# ==============================================================================
def raporu_yazdir(senaryo_adi, kural_adi, sonuc):
    """Tek bir senaryo-kural çifti için iş bazlı çizelgeyi ve özet metrikleri yazdırır."""
    print(f"\n{'='*72}")
    print(f"{senaryo_adi} | YÖNTEM: {kural_adi}")
    print(f"{'='*72}")
    for satir in sonuc["cizelge"]:
        print(
            f"{satir['ekip']} -> {satir['is_id']} | "
            f"Başla: {satir['baslangic_zamani']:3d}, Bitir: {satir['bitis_zamani']:3d} | "
            f"Teslim: {satir['teslim_tarihi']:3d} | Gecikme: {satir['gecikme']:2d} dk | "
            f"Ağ. Gecikme: {satir['agirlikli_gecikme']}"
        )
    print("-" * 72)
    print(f"Toplam Gecikme (Σ T_j)     : {sonuc['toplam_gecikme']} dk")
    print(f"Toplam Ağırlıklı Gecikme  : {sonuc['toplam_agirlikli_gecikme']}")
    print(f"Geciken İş Sayısı         : {sonuc['geciken_is_sayisi']}")
    print(f"Makespan (C_max)          : {sonuc['makespan']} dk")
    print(f"Ekip Çalışma Süreleri (dk): {sonuc['ekip_calisma_suresi']}")
    print(f"Ekip Kullanım Oranları (%): {sonuc['ekip_kullanim_yuzdesi']}")
    print(f"Zaman Ufku (H) / Big-M (M): {sonuc['zaman_ufku']} / {sonuc['big_m_sabiti']}")
    print(f"Big-M Kısıt Uygunluğu     : {sonuc['big_m_uygun']} (İhlal: {sonuc['big_m_ihlal']})")

def karsilastirma_tablosu_yazdir(sonuc_listesi):
    """Senaryo 1 ve Senaryo 2 için EDD ve ATC sonuçlarını tek tabloda karşılaştırır."""
    print("\n" + "=" * 108)
    print("SENARYO 1 VE SENARYO 2 - EDD vs ATC KARŞILAŞTIRMA TABLOSU")
    print("=" * 108)
    print(
        f"{'Senaryo':<20} | {'Yöntem':<12} | {'Ağ.Gec.':>7} | {'Top.Gec.':>8} | "
        f"{'Gec.İş':>6} | {'C_max':>6} | {'H / M':>6} | {'Big-M':>6} | {'E1/E2/E3/E4 (%)':<22}"
    )
    print("-" * 108)

    for senaryo_adi, yontem_adi, sonuc in sonuc_listesi:  # Her satırı tablo kolonlarına hizalayıp basıyoruz.
        oranlar = sonuc["ekip_kullanim_yuzdesi"]
        oran_metni = f"{oranlar['E1']}/{oranlar['E2']}/{oranlar['E3']}/{oranlar['E4']}"
        uygunluk = "Uygun" if sonuc["big_m_uygun"] else "İhlal"
        print(
            f"{senaryo_adi:<20} | {yontem_adi:<12} | {sonuc['toplam_agirlikli_gecikme']:>7} | "
            f"{sonuc['toplam_gecikme']:>8} | {sonuc['geciken_is_sayisi']:>6} | "
            f"{sonuc['makespan']:>6} | {sonuc['zaman_ufku']:>6} | {uygunluk:>6} | {oran_metni:<22}"
        )
    print("=" * 108)

# ==============================================================================
# 5. ÇALIŞTIRMA
# ==============================================================================
tablo_satirlari = []  # Karşılaştırma tablosunda toplanacak sonuç listesi.
detay_yazdir = True  # True ise iş bazlı raporları da yazar; False ise sadece özet tabloyu basar.

for senaryo_adi, is_listesi in [  # İki senaryoyu sırayla EDD ve ATC ile çalıştırıyoruz.
    ("Senaryo 1 (8 İş)", senaryo_1_isler),
    ("Senaryo 2 (15 İş)", senaryo_2_isler),
]:
    zaman_ufku, big_m_sabiti = big_m_hesapla(is_listesi)  # Senaryoya özel H ve M değerini alıyoruz.
    edd_sonuc = cizelge_olustur(is_listesi, teknik_ekipler, kural="EDD", big_m_sabiti=big_m_sabiti)  # EDD çizelgesi.
    atc_sonuc = cizelge_olustur(is_listesi, teknik_ekipler, kural="ATC", bakis_katsayisi=2.0, big_m_sabiti=big_m_sabiti)  # ATC çizelgesi.

    if detay_yazdir:  # İsteğe bağlı ayrıntılı çıktıları yazdırıyoruz.
        raporu_yazdir(senaryo_adi, "EDD", edd_sonuc)
        raporu_yazdir(senaryo_adi, "ATC (k=2.0)", atc_sonuc)

    tablo_satirlari.append((senaryo_adi, "EDD", edd_sonuc))  # Tablo satırına EDD sonucunu ekliyoruz.
    tablo_satirlari.append((senaryo_adi, "ATC (k=2.0)", atc_sonuc))  # Tablo satırına ATC sonucunu ekliyoruz.

karsilastirma_tablosu_yazdir(tablo_satirlari)  # Final karşılaştırma tablosunu ekrana basıyoruz.