"""
Senaryo 3: Üç Yol Mukayesesi (Atalet, Hırs, İtidal)
===================================================

3 farklı felsefi arketipin 100 adım boyunca aynı Küre-i Arz Ofisi şartlarındaki
varoluşsal seyrini benchmark eder.
"""

from ..simulation.engine import KureSimulasyonMotoru


def senaryo_uc_yol_mukayesesi(adim_sayisi: int = 40):
    motor = KureSimulasyonMotoru(baslangic_tarla=1500.0)

    print("=" * 75)
    print(" SENARYO 3: ÜÇ FELSEFİ YOL MUKAYESESİ (ATALET - HIRS - İTİDAL)")
    print("=" * 75)

    motor.calistir(adim_sayisi)

    print(f"\n{adim_sayisi} Adımlık Simülasyon Sonu Durum:")
    print("-" * 80)
    print(f"{'Ajan (Strateji)':<25} | {'Canlılık':<8} | {'Atalet Azabı':<12} | {'Kaygı':<8} | {'Huzur':<8} | {'Kesb':<8}")
    print("-" * 80)
    for a in motor.askerler:
        print(
            f"{a.ad:<25} | "
            f"{a.durum.canlilik:<8.1f} | "
            f"{a.durum.atalet_azabi:<12.1f} | "
            f"{a.durum.kaygi_seviyesi:<8.1f} | "
            f"{a.durum.huzur_skoru:<8.1f} | "
            f"{a.durum.toplam_kesb:<8.1f}"
        )
    print("-" * 80)
    print("\nFelsefi Çözümleme:")
    print("1. Zeyd (Atalet)  : Sebepleri terk etti; bedenen yaşasa da ruhen atalet azabına gömüldü.")
    print("2. Amr (Hırs)     : Sebepleri ilahlaştırdı; çok üretti ama kaygı ve stresle tükendi.")
    print("3. Salih (İtidal) : Sebeplere riayet etti, Rezzak'a güvendi; hem canlı hem huzurlu kaldı.")
    print("=" * 80)


if __name__ == "__main__":
    senaryo_uc_yol_mukayesesi()
