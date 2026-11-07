"""
Ontolojik ve Termodinamik Metrikler
===================================

README'deki ontolojiyi matematiksel ve sibernetik metriklere dönüştürür:
1. Kesb vs Halk Oranı: İnsanın emeğinin kozmik kudret karşısındaki yüzdesi.
2. Atalet Entropisi: Boş kalmanın zihinsel ve biyolojik çürüme katsayısı.
3. Huzur / Sekine İndeksi: Tevekkül ve meşguliyet dengesinden doğan denge.
"""

import math
from typing import Dict, Any


class OntolojikMetrikler:
    """Simülasyon sisteminin varoluşsal denge hesaplayıcısı."""

    @staticmethod
    def kesb_vs_halk_analizi(kesb_miktari: float, halk_enerjisi: float) -> Dict[str, float]:
        """
        Bir somun ekmek için:
        - Güneş nükleer reaktörü, Dünya'nın yörüngesi, su buharlaşması,
          toprak mikrobiyotası ve buğday DNA'sının harcadığı kudret = Halk-ı Hak (~99.9%)
        - İnsanın tohum atması, orak sallaması, ateşe sürmesi = Kesb-i Kul (~0.1%)
        """
        toplam_enerji = max(1e-6, kesb_miktari + halk_enerjisi)
        kesb_orani = (kesb_miktari / toplam_enerji) * 100.0
        halk_orani = (halk_enerjisi / toplam_enerji) * 100.0

        return {
            "kul_kesb_yuzdesi": round(kesb_orani, 3),
            "hakk_halk_yuzdesi": round(halk_orani, 3),
            "kesb_carpan_faktoru": round(halk_enerjisi / max(1.0, kesb_miktari), 1),
        }

    @staticmethod
    def atalet_entropisi(atalet_azabi: float, canlilik: float) -> float:
        """
        S_atalet = k * (Atalet / Canlilik)
        Canlılık azaldıkça ve atalet arttıkça sistemin iç entropisi patlar.
        'Atalet, vücud içinde ademdir, mevt-i müteharriktir.'
        """
        if canlilik <= 0.1:
            return 10.0
        orantilı_deger = atalet_azabi / max(1.0, canlilik)
        return round(math.log1p(orantilı_deger * 10.0), 3)

    @staticmethod
    def huzur_indeksi(canlilik: float, mesguliyet: float, kaygi: float, tevekkul: float) -> float:
        """
        Sekine = (Canlilik * 0.3 + Mesguliyet * 0.3) * (1 - Kaygi/120) * (Tevekkul)
        """
        temel = (canlilik * 0.4 + mesguliyet * 0.6)
        kaygi_faktoru = max(0.05, 1.0 - (kaygi / 100.0) * 0.8)
        tevekkul_faktoru = max(0.1, tevekkul)
        
        skor = temel * kaygi_faktoru * (0.5 + 0.5 * tevekkul_faktoru)
        return round(min(100.0, max(0.0, skor)), 2)

    @staticmethod
    def bereket_ve_infak_indeksi(toplam_infak: float, toplam_tuketilen: float) -> Dict[str, float]:
        """
        'Eğer şükrederseniz elbette size (nimetimi) artırırım.' (İbrahim, 7)
        Toplumdaki dayanışma ve infak oranı arttıkça 'Bereket Katsayısı' lineer olmayan şekilde yükselir.
        """
        tuketim_tabani = max(1.0, toplam_tuketilen)
        infak_orani = min(1.0, toplam_infak / tuketim_tabani)
        # Bereket çarpanı: 1.0 (infaksız) -> 2.5 (yüksek dayanışma)
        bereket_carpani = round(1.0 + 1.5 * (1.0 - math.exp(-2.5 * infak_orani)), 3)
        return {
            "infak_orani": round(infak_orani, 3),
            "bereket_carpani": bereket_carpani,
            "toplumsal_sekine": round(min(100.0, bereket_carpani * 40.0), 1),
        }

    @staticmethod
    def gini_esitsizlik_katsayisi(degerler: list[float]) -> float:
        """
        Askerler arasındaki pay dağılımının adaleti (0.0: Mutlak eşitlik, 1.0: Mutlak eşitsizlik).
        """
        if not degerler or len(degerler) <= 1:
            return 0.0
        sirali = sorted(degerler)
        n = len(sirali)
        toplam = sum(sirali)
        if toplam <= 0.0:
            return 0.0
        
        pay = 0.0
        for i, val in enumerate(sirali, 1):
            pay += (2 * i - n - 1) * val
        gini = pay / (n * toplam)
        return round(max(0.0, min(1.0, gini)), 3)

    @staticmethod
    def varolus_kalite_skoru(canlilik: float, huzur: float, free_energy: float, atalet_azabi: float) -> float:
        """
        Ajanın nihai varoluşsal iyilik hali (Wellness Score):
        Canlılık ve huzur pozitif; free energy ($F$) ve atalet azabı negatif etki eder.
        """
        pozitif = canlilik * 0.45 + huzur * 0.55
        fe_ceza = min(40.0, free_energy * 5.0)
        atalet_ceza = atalet_azabi * 0.3
        net = pozitif - fe_ceza - atalet_ceza
        return round(max(0.0, min(100.0, net)), 2)

    @staticmethod
    def telef_ve_israf_orani(israf_miktari: float, toplam_islenen: float) -> float:
        """
        İsraf Risalesi Prensibi:
        'İktisat ve kanaat, bereket ve şükrün sebebidir; israf ve hırs ise ziyan ve zevalin menbaıdır.'
        """
        toplam = max(1.0, israf_miktari + toplam_islenen)
        return round((israf_miktari / toplam) * 100.0, 2)
