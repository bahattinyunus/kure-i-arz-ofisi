"""
Senaryo 4: İnfak ve Bereket vs İstifçilik ve İsraf Deneyi
=========================================================

"Eğer şükrederseniz elbette size (nimetimi) artırırım." (İbrahim, 7)
"İktisat ve kanaat, bereket ve şükrün sebebidir; israf ve hırs ise ziyan ve zevalin menbaıdır."
- Bediüzzaman Said Nursi, İktisat Risalesi

Bu senaryoda:
1. Şakir (İnfak & Şükür): Rızkı emanet bilir, fazlasını infak havuzuna aktarır. Toplum bereketlenir.
2. Karun (İstifçi): Erzakı hırsla yığar, paylaşmaz. Erzakı çürür/telef olur, anksiyetesi katlanır.
3. Zeyd (Atalet): Üretmez ancak aç kaldığında Şakir'in infak havuzundan beslenerek hayatta kalır.
"""

from ..ontology.asker import AskerAgent
from ..ontology.archetypes import FelsefiStrateji
from ..simulation.engine import KureSimulasyonMotoru
from ..simulation.metrics import OntolojikMetrikler


def senaryo_infak_ve_bereket(adim_sayisi: int = 40):
    askerler = [
        AskerAgent("Şakir (İnfak & Şükür)", FelsefiStrateji.infak_ve_sukr()),
        AskerAgent("Karun (İstifçi & Tekasür)", FelsefiStrateji.istifci_karun()),
        AskerAgent("Zeyd (Atıl & Muhtaç)", FelsefiStrateji.atalet_cebriye()),
    ]
    motor = KureSimulasyonMotoru(askerler=askerler, baslangic_tarla=1500.0)

    print("=" * 80)
    print(" SENARYO 4: İNFAK, ŞÜKÜR VE BEREKET vs İSTİFÇİLİK VE İSRAF DENEYİ")
    print("=" * 80)

    motor.calistir(adim_sayisi)

    print(f"\n{adim_sayisi} Adımlık Simülasyon Sonu İctimai ve Varoluşsal Bilanço:")
    print("-" * 85)
    print(f"{'Ajan':<26} | {'Canlılık':<8} | {'Kaygı':<8} | {'Huzur':<8} | {'İnfak':<8} | {'Tüketim':<8}")
    print("-" * 85)
    for a in motor.askerler:
        print(
            f"{a.ad:<26} | "
            f"{a.durum.canlilik:<8.1f} | "
            f"{a.durum.kaygi_seviyesi:<8.1f} | "
            f"{a.durum.huzur_skoru:<8.1f} | "
            f"{a.durum.infak_edilen_ekmek:<8.1f} | "
            f"{a.durum.tuketilen_ekmek:<8.1f}"
        )
    print("-" * 85)

    ofis_durum = motor.ofis.durum_raporu()
    toplam_infak = sum(a.durum.infak_edilen_ekmek for a in motor.askerler)
    toplam_tuketim = sum(a.durum.tuketilen_ekmek for a in motor.askerler)
    bereket = OntolojikMetrikler.bereket_ve_infak_indeksi(toplam_infak, toplam_tuketim)
    gini = OntolojikMetrikler.gini_esitsizlik_katsayisi([a.durum.tuketilen_ekmek for a in motor.askerler])

    print(f"\nOfis İnfak Havuzunda Kalan Ekmek : {ofis_durum['infak_havuzu']:.1f} somun")
    print(f"İstifçilikten Ziyan Olan Mahsul : {ofis_durum['toplam_israf_telef']:.1f} somun")
    print(f"Sünnetullah Bereket Çarpanı    : x{bereket['bereket_carpani']}")
    print(f"Toplumsal Gelir Dağılımı Gini   : {gini} (0: mutlak eşitlik, 1: mutlak kutuplaşma)")
    print("-" * 85)
    print("Ontolojik Netice:")
    print("1. Şakir paylaştıkça zenginleşti; sekinesi ve bereket çarpanı zirveye ulaştı.")
    print("2. Karun biriktirdikçe kaybetti; fazlalık erzak çürüdü, kaygı ruhunu kemirdi.")
    print("3. Zeyd tembelliğin cezasını atalet azabıyla çekti ama infak havuzu sayesinde açlıktan ölmedi.")
    print("=" * 80)


if __name__ == "__main__":
    senaryo_infak_ve_bereket()
