# -*- coding: utf-8 -*-
"""
Created on Sat Oct 17 17:26:01 2026

@author: PC
"""

import random as rand
teorie=2.71828
for N in [10,100,1000,10000]:
    tekrarSonuclari=[]
    for tekrar in range(5):
        toplamAdim=0
        for i in range(N):
            toplam=0
            
            while toplam<=1:
                
                toplam+=rand.random()
                toplamAdim +=1
        tahmin=toplamAdim/N
        tekrarSonuclari.append(round(tahmin,4))
        ortalama=round(sum(tekrarSonuclari) / 5,4)
        hata=round(abs(ortalama-teorie),4)
    print(f"N= {N}")
    print("ortalama tahmin", ortalama)
    print("teorik değer ", teorie)
    print("mutlak değer hata", hata)