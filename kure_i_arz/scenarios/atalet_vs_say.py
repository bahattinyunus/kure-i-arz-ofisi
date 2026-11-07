"""
Senaryo 1: Atalet Azabı vs Sa'y Hayatı
=====================================

"Atalet, vücud içinde ademdir, mevt-i müteharriktir.
 Sa'y ise, adem içinde vücuttur, hayat-ı müteyakkızdır."
- Bediüzzaman Said Nursi

Bu deneyde iki asker karşılaştırılır:
1. Tembel Asker: 'Hükümet nasıl olsa erzak koydu' deyip yatar.
2. Sa'y Ehli Asker: Vazifeyi 'eğlence ve meşguliyet' bilip çalışır.

Gözlenen:
Tembel askerin yiyeceği olsa dahi içsel entropisi tavan yapar ve
'hareketli bir ölü' haline gelir.
"""

from ..ontology.asker import AskerAgent
from ..ontology.archetypes import FelsefiStrateji
from ..simulation.engine import KureSimulasyonMotoru
from ..simulation.metrics import OntolojikMetrikler


def senaryo_atalet_vs_say(adim_sayisi: int = 30):
    tembel = AskerAgent("Tembel Asker (Cebriye)", FelsefiStrateji.atalet_cebriye())
    caliskan = AskerAgent("Sa'y Ehli (Sünnetullah)", FelsefiStrateji.itidal())

    motor = KureSimulasyonMotoru(askerler=[tembel, caliskan], baslangic_tarla=500.0)
    # Önceden sofraya biraz hazır ekmek koyalım ki açlıktan değil ataletten muzdarip olsun
    motor.ofis.lojistik.sofra_ekmek = 50.0

    print("=" * 70)
    print(" SENARYO 1: ATALET AZABI (MEVT-İ MÜTEHARRİK) VS SA'Y HAYATI")
    print("=" * 70)

    for i in range(adim_sayisi):
        kayit = motor.tek_adim_ilerlet()

    print(f"\n{adim_sayisi} Adım Sonrası Durum:")
    print("-" * 70)
    say_basligi = "Sa'y Ehli Asker"
    print(f"{'Metrik':<25} | {'Tembel Asker':<20} | {say_basligi:<20}")
    print("-" * 70)
    print(f"{'Canlılık (Hayat)':<25} | {tembel.durum.canlilik:<20.1f} | {caliskan.durum.canlilik:<20.1f}")
    print(f"{'Atalet Azabı (Entropi)':<25} | {tembel.durum.atalet_azabi:<20.1f} | {caliskan.durum.atalet_azabi:<20.1f}")
    print(f"{'Meşguliyet Neşesi':<25} | {tembel.durum.mesguliyet_nesesi:<20.1f} | {caliskan.durum.mesguliyet_nesesi:<20.1f}")
    print(f"{'Huzur / Sekine Skoru':<25} | {tembel.durum.huzur_skoru:<20.1f} | {caliskan.durum.huzur_skoru:<20.1f}")
    print(f"{'Toplam Faydalı Kesb':<25} | {tembel.durum.toplam_kesb:<20.1f} | {caliskan.durum.toplam_kesb:<20.1f}")
    print("-" * 70)

    entropi_tembel = OntolojikMetrikler.atalet_entropisi(tembel.durum.atalet_azabi, tembel.durum.canlilik)
    entropi_caliskan = OntolojikMetrikler.atalet_entropisi(caliskan.durum.atalet_azabi, caliskan.durum.canlilik)

    print(f"Tembel Asker Entropi Değeri: {entropi_tembel} (Varoluşsal Çürüme)")
    print(f"Sa'y Ehli Entropi Değeri   : {entropi_caliskan} (Dinamik Denge)")
    print("\nSonuç: Hazır ekmeği olmasına rağmen çalışmayan asker atalet azabına düşmüş,")
    print("çalışan asker ise meşguliyet sayesinde zinde ve mesut kalmıştır.")
    print("=" * 70)


if __name__ == "__main__":
    senaryo_atalet_vs_say()
