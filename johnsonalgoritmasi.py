# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 22:07:46 2026

@author: PC
"""

def johnson_kuralı(is_listesi):
    # İşlenmemiş işlerin bir kopyasını alıyoruz
    kalan_isler = is_listesi.copy()
    sol_kisim = []
    sag_kisim = []
    
    while kalan_isler:
        min_sure = float('inf')
        en_iyi_is = None
        hedef_makine = None
        
        # Kalan işler arasında en kısa süreyi bulma
        for is_adi, sureler in kalan_isler.items():
            for makine_idx in [0, 1]:
                if sureler[makine_idx] < min_sure:
                    min_sure = sureler[makine_idx]
                    en_iyi_is = is_adi
                    hedef_makine = makine_idx
        
        # Süre ilk makinedeyse başa, ikinci makinedeyse sona ekle
        if hedef_makine == 0:
            sol_kisim.append(en_iyi_is)
        else:
            sag_kisim.insert(0, en_iyi_is)
            
        del kalan_isler[en_iyi_is]
        
    return sol_kisim + sag_kisim

# Kullanım örneği: {'İş Adı': [Makine 1 Süresi, Makine 2 Süresi]}
veri = {
    'İş 1': [3, 5],
    'İş 2': [8, 2],
    'İş 3': [5, 4],
    'İş 4': [1, 7]
}

optimal_siralama = johnson_kuralı(veri)
print("Optimum Çizelge Sıralaması:", optimal_siralama)