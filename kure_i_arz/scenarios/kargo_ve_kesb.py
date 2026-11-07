"""
Senaryo 2: Kesb-i Kul vs Halk-ı Hak (Kargo Filosu ve Amelelik)
=============================================================

"Biz sadece toprağı süren, tohumu atan, hasadı kaldıran ve değirmende
öğüten işçileriz. Tohumun içindeki DNA'yı programlayan, güneşi reaktör
gibi çalıştıran, yağmuru bir kargo filosu gibi indiren Hükümettir."

Bu senaryo, tek bir somun ekmeğin arkasındaki Hükümet (Halk) ve Asker (Kesb)
enerji katkısını hesaplar.
"""

from ..ontology.asker import AskerAgent
from ..ontology.archetypes import FelsefiStrateji
from ..simulation.engine import KureSimulasyonMotoru
from ..simulation.metrics import OntolojikMetrikler


def senaryo_kargo_ve_kesb(adim_sayisi: int = 40):
    asker = AskerAgent("Salih İşçi", FelsefiStrateji.itidal())
    motor = KureSimulasyonMotoru(askerler=[asker], baslangic_tarla=200.0)

    print("=" * 70)
    print(" SENARYO 2: KESB-İ KUL VS HALK-I HAK ENERJİ BİLANÇOSU")
    print("=" * 70)

    # Varsayılan 40 adım = 1 tam yıllık mevsim döngüsü
    motor.calistir(adim_sayisi)

    analiz = OntolojikMetrikler.kesb_vs_halk_analizi(
        motor.toplam_kesb, motor.hukumet.toplam_halk_edilen_enerji
    )

    print(f"Hükümet'in Halk Ettiği Kozmik Enerji (Güneş, Yağmur, DNA): {motor.hukumet.toplam_halk_edilen_enerji:.1f} Joule/Birim")
    print(f"Askerin Sarf Ettiği Kesb (Tohum atma, taşıma, öğütme)    : {motor.toplam_kesb:.1f} Joule/Birim")
    print("-" * 70)
    print(f"HAKK'IN HALK ORANI (Kozmik Yaratılış) : %{analiz['hakk_halk_yuzdesi']:.3f}")
    print(f"KULUN KESB ORANI   (İnsani Efor)      : %{analiz['kul_kesb_yuzdesi']:.3f}")
    print(f"Bereket Çarpan Faktörü                : 1'e {analiz['kesb_carpan_faktoru']} kat")
    print("-" * 70)
    print("Teorem Doğrulaması:")
    print("İnsan ekmeği 'kendi yarattığını' iddia edemez.")
    print("İnsanın payı %0.1'lik tetikleyici anahtar çevirmedir.")
    print("Geri kalan %99.9'luk fabrikayı Hükümet (Sâni-i Zülcelâl) bedelsiz çalıştırmıştır.")
    print("=" * 70)


if __name__ == "__main__":
    senaryo_kargo_ve_kesb()
