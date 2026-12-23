# -*- coding: utf-8 -*-
"""
Created on Sat Oct 17 14:34:07 2026

@author: PC
"""

import random as rand
teorikPi=3.14159
for N in [10,100,1000,10000]:
    tekrarSonuclari=[]
    for tekrar in range(5):
        daireIci=0
        for i in range(N):
            x=rand.random()
            y=rand.random()
            
            if x*x+y*y<=1 :
                daireIci+=1
        tahmin=4*daireIci/N
        tekrarSonuclari.append(round(tahmin,4))
    
    ortalama=round(sum(tekrarSonuclari)/5,4)
    hata=round(abs(ortalama-teorikPi),4)
    
    print(f"N= {N}")
    print("5 tekrar :", tekrarSonuclari)
    print("Ortalama tahmin :",ortalama)
    print("Teorik değer :" , teorikPi)
    print("Mutlak hata :", hata)