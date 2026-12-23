# -*- coding: utf-8 -*-
"""
Created on Sat Oct 17 14:46:47 2026

@author: PC
"""

print ("Günlük stil asistanına hoş geldiniz !")
while True:
    dereceMetin=input("Bugün hava kaç derece (Celsius)? :").strip()
    try:
        derece=float(dereceMetin)
        break
    except ValueError:
        print("Hatalı giriş yaptınız. Dereceyi sayı olarak girin! \n")
        
havaDurumu=input("\n Hava durumu nasıl? (Güneşli/ Yağmurlu/Karlı/Rüzgarlı/Bulutlu):").strip().lower()
print("\n Bugün ne giymek istersin?")
print("1- Pantolon/ Standart kombin")
print("2- Elbise")
print("3- Fark etmez, ikisini de göster")
tarzTercihi=input("Tercihini yaz(1,2 ya da 3) :").strip()
print("\n"+"="*50)
print("===Günün Kombin Tavsiyesi===")
print("="*50 +"\n")
if derece<5 :
    print(f"Hava çok soğuk ({derece})!\n")
    if havaDurumu=="karlı":
        print("Tavsiye renkler :Bordo, gri,yeşil, siyah")
        print("Tavsiye kumaşlar: Kalın yün, termal kumaş, kaşmir")
        if tarzTercihi in ["1","3"]:
            print("Pantolon kombini : mont, termal içlik, kalın kazak, kışlık pantolon ve kar botu")
        if tarzTercihi in ["2","3"]:
            print("Elbise kombini : kaban, boğazlı triko elbise, kalın termal külotlu çorap, bot")
        print("aksesuar : atkı, bere, su geçirmez eldiven")
    elif havaDurumu=="yağmurlu":
        print("Tavsiye renkler : Haki, siyah, antrasit, mavi")
        print("Tavsiye kumaş : su geçirmez kumaş, polar, yün")
        if tarzTercihi in ["1","3"]:
            print("Pantolon kombini :kaban, yün kazak, paçaları çamur olmayacak pantolon, çizme")
        if tarzTercihi in ["2", "3"]:
            print("Elbise kombini: kaban, uzun kollu kalın elbise, su geçirmez bot ")
        print("aksesuar : şemsiye")
        
    else:
        print("Tavsiye renkler : kahve tonları, krem, lacivert")
        print("Tavsiye kumaşlar : yünlü, içi tüylü kumaşlar")
        if tarzTercihi in ["1","3"]:
            print("Pantolon kombini : mont, kalın kazak, kadife pantolon ve spor ayakkabı")
        if tarzTercihi in ["2", "3"]:  
            print("Elbise kombini: kaban, triko midi elbise, çorap, bot ")
        print("aksesuar : atkı, bere")
elif 5<=derece<15 :
    print(f"Hava serin ({derece}). \n")
    if havaDurumu=="yağmurlu" :
        print("Tavsiye renkler : taba, kiremit, koyu mavi ")
        print("Tavsiye kumaş :koton, deri")
        if tarzTercihi in ["1","3"]:
            print("Pantolon kombini : triko kazak, jean ve spor ayakkabı, deri ceket")
        if tarzTercihi in ["2", "3"]:  
            print("Elbise kombini: trençkot, gömlekelbise, çorap, bot ") 
        print("aksesuar : şemsiye, deri eldiven")
    elif havaDurumu=="güneeşli":
        print("Tavsiye renkler : bej,pembe,taş rengi,pudra")
        print("Tavsiye kumaş : kot, orta kalınlıkta triko")
        if tarzTercihi in ["1","3"]:
            print("Pantolon kombini : ince kazak, jean ve spor ayakkabı, mevsimlik ceket")
        if tarzTercihi in ["2", "3"]:  
            print("Elbise kombini: hırka, çiçekli elbise, çorap, spor ") 
        print("aksesuar : güneş gözlüğü, fular")
    else:
        print("Tavsiye renkler : bej,kahverengi, asker yeşili")
        print("Tavsiye kumaş : oamuklu sweat kumaşı, triko")
        if tarzTercihi in ["1","3"]:
            print("Pantolon kombini : sweatshirt, jean ve spor ayakkabı, ceket")
        if tarzTercihi in ["2", "3"]:  
            print("Elbise kombini: hırka, triko elbise, çorap, spor ") 
        print("aksesuar : ince şal")
elif 15<=derece<23:
    print(f"Hava ılık ve açık ({derece}).\n")
    if havaDurumu=="güneeşli":
        print("Tavsiye renkler : beyaz, bebe mavisi, lila ,açık pembe")
        print("Tavsiye kumaş : pamuk, viskon, ince denim")
        if tarzTercihi in ["1","3"]:
            print("Pantolon kombini : pamuk tişört, jean ve spor ayakkabı, hırka")
        if tarzTercihi in ["2", "3"]:  
            print("Elbise kombini: uçuş elbise, beyaz spor ") 
        print("aksesuar : güneş gözlüğü, fular")
    elif havaDurumu=="yağmurlu" :
         print("Tavsiye renkler : mint yeşili, açık gri, mavi, bordo")
         print("Tavsiye kumaş :pamuk, ince yağmurluk kumaşı")
         if tarzTercihi in ["1","3"]:
             print("Pantolon kombini : paamuklu uzun kollu kazak, jean ve spor ayakkabı, yağmurluk")
         if tarzTercihi in ["2", "3"]:  
             print("Elbise kombini: dökümlü elbise, çorap,yağmurluk , çizme") 
         print("aksesuar : şemsiye")
    else:
         print("Tavsiye renkler :haki,hardal, turuncu")
         print("Tavsiye kumaş : müslin, pamuklu, keten")
         if tarzTercihi in ["1","3"]:
             print("Pantolon kombini : dökümlü gömlek, spor ayakkabı, kumaş pantolon")
         if tarzTercihi in ["2", "3"]:  
             print("Elbise kombini: kemerli gömlek elbise, spor ") 
         print("aksesuar : ince şal")
else:
    print(f"Hava oldukça sıcak({derece}).\n")
    if havaDurumu=="güneeşli":
        print("Tavsiye renkler : beyaz, sarı,lila ,turkuaz")
        print("Tavsiye kumaş : keten, ince pamuk")
        if tarzTercihi in ["1","3"]:
            print("Pantolon kombini : keten gömlek, jean ve spor ayakkabı")
        if tarzTercihi in ["2", "3"]:  
            print("Elbise kombini: keten elbise, spor ") 
        print("aksesuar : güneş gözlüğü, hasır şapka")
    else:
         print("Tavsiye renkler : pastel yeşili, beyaz, açık toprak tonları")
         print("Tavsiye kumaş : bambu, ince kumaş")
         if tarzTercihi in ["1","3"]:
             print("Pantolon kombini : salaş üst, şort ve sandalet")
         if tarzTercihi in ["2", "3"]:  
             print("Elbise kombini:pamuklu elbise, spor ") 
         print("aksesuar : güneş gözlüğü")
print("\n Seçimlerin hazır, harika görünüyorsun")
    