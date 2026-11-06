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
