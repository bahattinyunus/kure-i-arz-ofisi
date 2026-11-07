"""
Senaryo 5: Bilişsel Sibernetik & Aktif İnference (Karl Friston) Analizi
======================================================================

Free Energy Principle (FEP) ve Karl Friston sibernetiği perspektifinden:
Ajanların duyusal kestirim hatası (prediction error), epistemik doyum ve
varyasyonel serbest enerji ($F$) eğrilerinin karşılaştırması.

Friston Hipotezi:
"Bir biyolojik sistem ancak eylem ve algı döngüsüyle iç serbest enerjisini minimize edebilir.
Atalet (eylemsizlik) sensory deprivation doğurur ve içsel tahmin modelini felç eder."
"""

from ..ontology.asker import AskerAgent
from ..ontology.archetypes import FelsefiStrateji
from ..simulation.engine import KureSimulasyonMotoru
from ..simulation.metrics import OntolojikMetrikler


def senaryo_aktif_inference(adim_sayisi: int = 40):
    motor = KureSimulasyonMotoru()

    print("=" * 85)
    print(" SENARYO 5: BİLİŞSEL SİBERNETİK & AKTİF İNFERENCE (KARL FRISTON) DENEYİ")
    print("=" * 85)

    motor.calistir(adim_sayisi)

    print(f"\n{adim_sayisi} Adım Sonunda Bilişsel Termodinamik Telemetri Tablosu:")
    print("-" * 88)
    print(f"{'Ajan':<22} | {'Free Energy (F)':<16} | {'Epistemik Doyum':<17} | {'Tahmin Hatası':<15} | {'Varoluş Skoru':<12}")
    print("-" * 88)

    for asker in motor.askerler:
        ai_model = motor.aktif_inference_modelleri[asker.ad]
        durum = ai_model.durum
        varolus_skoru = OntolojikMetrikler.varolus_kalite_skoru(
            asker.durum.canlilik,
            asker.durum.huzur_skoru,
            durum.variational_free_energy,
            asker.durum.atalet_azabi,
        )
        print(
            f"{asker.ad:<22} | "
            f"F = {durum.variational_free_energy:<12.3f} | "
            f"{durum.epistemik_doyum:<17.1f} | "
            f"{durum.tahmin_hatasi:<15.3f} | "
            f"{varolus_skoru:<12.1f}"
        )
    print("-" * 88)
    print("\nBilişsel & Sibernetik Çıkarımlar:")
    print("1. Salih (İtidal) : Eylem-algı döngüsü aktiftir; epistemic foraging ile Free Energy (F) minimumda tutulur.")
    print("2. Zeyd (Atalet)  : Çevreye eylem yapmadığı için tahmin hatası birikir, Free Energy patlar (depresif entropi).")
    print("3. Amr (Hırs)     : Eylemi fazladır ancak tevekkülsüzlükten kaynaklanan karmaşıklık (complexity penalty) F'i yükseltir.")
    print("=" * 85)


if __name__ == "__main__":
    senaryo_aktif_inference()
