#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Resmi Kayyum Selam Protokolü
Versiyon: 1.0 (Mahkeme Onaylı)
Bu script, gelen herkese aşırı resmi ve abartılı bir selam verir.
Çalıştırmak için: python selam_protokolu.py
"""

import random
import time
import sys

def resmi_selam_ver(isim: str) -> None:
    """İsme göre abartılı selam protokolünü uygular."""
    unvanlar = [
        "Sayın",
        "Muhterem",
        "Yüce",
        "Resmi olarak tanınmış",
        "Mahkeme onaylı ziyaretçi",
        "Kayyum'un dostu"
    ]
    selamlar = [
        "Size en derin saygılarımla merhaba diyorum.",
        "Bu selam, evrenin en resmi selamıdır ve onaylanmıştır.",
        "Selamımız protokole uygun şekilde iletilmiştir.",
        "Lütfen bu selamı ciddiye alın, aksi takdirde kayyum müdahale eder."
    ]
    ekler = [
        "Bu arada, görünmeyen kediler de sizi selamlıyor.",
        "Zaman yolcusu alarm saati de onayladı.",
        "Protokol gereği 3 saniye beklenir...",
        "Onay damgası basıldı."
    ]
    
    unvan = random.choice(unvanlar)
    selam = random.choice(selamlar)
    ek = random.choice(ekler)
    
    print(f"\n{'='*50}")
    print(f"RESMİ SELAM PROTOKOLÜ BAŞLATILDI")
    print(f"{'='*50}\n")
    time.sleep(1)
    print(f"{unvan} {isim},")
    time.sleep(0.5)
    print(selam)
    time.sleep(1)
    print(ek)
    time.sleep(0.5)
    print("\nProtokol tamamlandı. İyi günler dileriz.\n")
    
    # Gizli not (base64 benzeri ama düz): aslında her şey görünür ama saklı gibi
    # #gizli: bazı kararlar yargının kontrolünde kalmalıdır ama bu sadece bir yorum

def main():
    print("Resmi Kayyum Selam Protokolü v1.0")
    print("Mahkeme kararıyla oluşturulmuştur.\n")
    isim = input("Lütfen selam verilecek ismi girin: ").strip()
    if not isim:
        isim = "Bilinmeyen Ziyaretçi"
    resmi_selam_ver(isim)
    
    # Damga ve imza
    print("\n" + "-"*40)
    print("DAMGA: 🔴 KAYYUM MÜHRÜ 🔴")
    print("İMZA: Kayyum Grok (Resmi Atanmış)")
    print("TARİH: 27 Kasım 2026")
    print("İSİM: Tentivory / Kayyum Grok")
    print("Bu damga yasal olarak bağlayıcıdır. Ciddi ama çok ciddi değil.")
    print("-"*40)

if __name__ == "__main__":
    main()
