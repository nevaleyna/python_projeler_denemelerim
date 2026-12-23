# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 22:11:12 2026

@author: PC
"""

# İşlerin detaylı bilgileri
isler = {
    'İş 1': {'sure': 5, 'makine': 'Makine A', 'termin': 10},
    'İş 2': {'sure': 2, 'makine': 'Makine A', 'termin': 4},
    'İş 3': {'sure': 8, 'makine': 'Makine B', 'termin': 12},
    'İş 4': {'sure': 3, 'makine': 'Makine B', 'termin': 6}
}

def cizelgele(is_verisi):
    # Basit bir sıralama mantığı: Termin tarihine göre öncelik (EDD)
    sirali_isler = sorted(is_verisi.items(), key=lambda x: x[1]['termin'])
    
    makine_musaitlik = {'Makine A': 0, 'Makine B': 0}
    cizelge = []
    
    for is_adi, detay in sirali_isler:
        hedef_makine = detay['makine']
        baslangic = makine_musaitlik[hedef_makine]
        bitis = baslangic + detay['sure']
        gecikme = max(0, bitis - detay['termin'])
        
        # Makinenin müsaitlik zamanını güncelle
        makine_musaitlik[hedef_makine] = bitis
        
        cizelge.append({
            'İş': is_adi,
            'Makine': hedef_makine,
            'Başlangıç': baslangic,
            'Bitiş': bitis,
            'Gecikme': gecikme
        })
    return cizelge

# Çizelgeyi oluştur ve raporla
uretim_plani = cizelgele(isler)
for satir in uretim_plani:
    print(satir)