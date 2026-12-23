# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 22:01:32 2026

@author: PC
"""

is_emirleri = [
    {"id": "IE-01", "uzmanlik": "Elektrik", "sure": 3, "termin": 6,  "onem": 4},
    {"id": "IE-02", "uzmanlik": "Mekanik",  "sure": 5, "termin": 9,  "onem": 2},
    {"id": "IE-03", "uzmanlik": "Elektrik", "sure": 2, "termin": 4,  "onem": 5},
    {"id": "IE-04", "uzmanlik": "Yazilim",  "sure": 4, "termin": 10, "onem": 3},
    {"id": "IE-05", "uzmanlik": "Elektrik", "sure": 6, "termin": 12, "onem": 3},
    {"id": "IE-06", "uzmanlik": "Mekanik",  "sure": 2, "termin": 5,  "onem": 4},
]

ekipler = {
    "Ekip-Elektrik-1": "Elektrik",
    "Ekip-Elektrik-2": "Elektrik",
    "Ekip-Mekanik-1":  "Mekanik",
    "Ekip-Yazilim-1":  "Yazilim",
}

KURALLAR = ("SPT", "EDD", "WSPT")


def is_emirleri_dogrula(isler):
    for is_emri in isler:
        if is_emri["sure"] <= 0:
            raise ValueError(f"{is_emri['id']} icin islem suresi pozitif olmalidir.")
        if is_emri["onem"] <= 0:
            raise ValueError(f"{is_emri['id']} icin onem katsayisi pozitif olmalidir.")


def isleri_sirala(isler, kural):
    if kural == "SPT":
        return sorted(isler, key=lambda x: (x["sure"], x["termin"], x["id"]))
    if kural == "EDD":
        return sorted(isler, key=lambda x: (x["termin"], x["sure"], x["id"]))
    if kural == "WSPT":
        return sorted(isler, key=lambda x: (-(x["onem"] / x["sure"]), x["sure"], x["id"]))
    raise ValueError(f"Gecersiz kural: {kural}. Gecerli kurallar: {KURALLAR}")


def uygun_ekibi_sec(uzmanlik, ekip_uzmanliklari, ekip_saati):
    uygun_ekipler = [
        ekip for ekip, ekip_uzmanligi in ekip_uzmanliklari.items()
        if ekip_uzmanligi == uzmanlik
    ]
    if not uygun_ekipler:
        raise ValueError(f"'{uzmanlik}' uzmanliginda tanimli ekip bulunamadi.")
    return min(uygun_ekipler, key=lambda ekip: (ekip_saati[ekip], ekip))


def ozet_hesapla(kural, kayitlar, ekip_saati):
    return {
        "kural": kural,
        "makespan": max(ekip_saati.values()) if ekip_saati else 0,
        "toplam_tamamlanma": sum(k["bitis"] for k in kayitlar),
        "toplam_gecikme": sum(k["gecikme"] for k in kayitlar),
        "toplam_agirlikli_gecikme": sum(k["agirlikli_gecikme"] for k in kayitlar),
        "geciken_is_sayisi": sum(1 for k in kayitlar if k["gecikme"] > 0),
    }


def cizelgele(isler, ekip_uzmanliklari, kural):
    is_emirleri_dogrula(isler)
    ekip_saati = {ekip: 0 for ekip in ekip_uzmanliklari}
    kayitlar = []

    for is_emri in isleri_sirala(isler, kural):
        secilen_ekip = uygun_ekibi_sec(is_emri["uzmanlik"], ekip_uzmanliklari, ekip_saati)

        baslangic = ekip_saati[secilen_ekip]
        bitis = baslangic + is_emri["sure"]
        gecikme = max(0, bitis - is_emri["termin"])
        agirlikli_gecikme = gecikme * is_emri["onem"]

        ekip_saati[secilen_ekip] = bitis

        kayitlar.append({
            "kural": kural,
            "is_id": is_emri["id"],
            "uzmanlik": is_emri["uzmanlik"],
            "ekip": secilen_ekip,
            "baslangic": baslangic,
            "bitis": bitis,
            "termin": is_emri["termin"],
            "gecikme": gecikme,
            "agirlikli_gecikme": agirlikli_gecikme,
        })

    return kayitlar, ozet_hesapla(kural, kayitlar, ekip_saati)


def karsilastirma_tablosu_yazdir(ozetler):
    print("\n=== KURAL KARSILASTIRMA OZETI ===")
    print(
        f"{'Kural':<7} | {'Makespan':<8} | {'Top.Tamam.':<10} | "
        f"{'Top.Gec.':<8} | {'Ag.Gecikme':<10} | {'Geciken':<7}"
    )
    print("-" * 68)
    for o in ozetler:
        print(
            f"{o['kural']:<7} | {o['makespan']:<8} | {o['toplam_tamamlanma']:<10} | "
            f"{o['toplam_gecikme']:<8} | {o['toplam_agirlikli_gecikme']:<10} | "
            f"{o['geciken_is_sayisi']:<7}"
        )


def detay_plan_yazdir(kural, kayitlar):
    print(f"\n--- {kural} Is Emri Plani ---")
    for k in kayitlar:
        print(
            f"  {k['is_id']} ({k['uzmanlik']}) -> {k['ekip']} | "
            f"[{k['baslangic']}-{k['bitis']}] | Termin: {k['termin']} | "
            f"Gecikme: {k['gecikme']} | Ag.Gecikme: {k['agirlikli_gecikme']}"
        )


if __name__ == "__main__":
    tum_ozetler = []
    for kural_adi in KURALLAR:
        plan, ozet = cizelgele(is_emirleri, ekipler, kural_adi)
        tum_ozetler.append(ozet)
        detay_plan_yazdir(kural_adi, plan)

    karsilastirma_tablosu_yazdir(tum_ozetler)