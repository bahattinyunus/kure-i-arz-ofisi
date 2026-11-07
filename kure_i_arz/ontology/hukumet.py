"""
Hükümet (Rezzak / Sâni-i Zülcelâl) Ontolojisi
============================================

Metafordaki 'Hükümet', hayatı veren ve o hayatın sürekliliği için gereken
tüm enerjiyi, maddeyi ve nizamı 'yoktan var eden' (Halk) mutlak kaynaktır.

Temel Teorem İlkesi:
Asker erzakı yoktan var etmez; hükümet erzakı hazırlar ve ofise yığar.
İnsanın gücü güneşi yakmaya, buluttan su indirmeye, buğdayın genetik kodunu
yazmaya yetmez. Bunlar mutlak Kudret'in tasarrufundadır.
"""

from dataclasses import dataclass
from typing import Dict, List, Any
import math


@dataclass
class KozmikKaynak:
    """
    Kainatın işletim sistemi girdileri:
    Güneş radyasyonu, hidrolojik çevrim, fotosentetik potansiyel.
    """
    gunes_enerjisi: float = 1000.0   # Lux / Enerji akısı
    yagmur_kargosu: float = 100.0    # Su döngüsü kapasitesi
    toprak_bereketi: float = 1.0     # Mineral/kimyasal sentez katsayısı
    kanun_kararliligi: float = 1.0   # Sünnetullah sabitliği (entropi regülasyonu)


class Hukumet:
    """
    Sistemin ana yöneticisi (Supreme Sovereign Provider).
    Hayat bahşeder, temel rızkı garanti eder (Rezzakiyet),
    ancak işleme ve toplama emeğini insana meşguliyet olarak bırakır.
    """

    def __init__(self, cömertlik_katsayisi: float = 1.0):
        self.cömertlik_katsayisi = cömertlik_katsayisi
        self.kozmik_kaynak = KozmikKaynak()
        self.toplam_halk_edilen_enerji = 0.0
        self.garanti_edilen_riztan_kalan = 100000.0
        self.hukumet_mesajlari: List[str] = []

    def kozmik_cevrimi_besle(self, mevsim_indeksi: float) -> KozmikKaynak:
        """
        Mevsimsel döngülere göre dünyayı ve ofisi canlandıran enerjiyi sevk eder.
        mevsim_indeksi: 0.0 (Kış) -> 0.5 (Yaz) döngüsü.
        """
        gunes_faktoru = 0.6 + 0.4 * math.sin(mevsim_indeksi * 2 * math.pi)
        yagmur_faktoru = 0.7 + 0.3 * math.cos(mevsim_indeksi * 2 * math.pi)

        self.kozmik_kaynak.gunes_enerjisi = 1000.0 * gunes_faktoru * self.cömertlik_katsayisi
        self.kozmik_kaynak.yagmur_kargosu = 100.0 * yagmur_faktoru * self.cömertlik_katsayisi
        self.kozmik_kaynak.toprak_bereketi = 1.0 * (gunes_faktoru + yagmur_faktoru) / 2.0

        enerji_uretimi = self.kozmik_kaynak.gunes_enerjisi + self.kozmik_kaynak.yagmur_kargosu * 5
        self.toplam_halk_edilen_enerji += enerji_uretimi
        return self.kozmik_kaynak

    def riziki_garanti_et(self, asker_sayisi: int) -> float:
        """
        Rezzakiyet İlkesi:
        'Yeryüzünde hiçbir canlı yoktur ki, rızkı Allah'a ait olmasın.' (Hûd, 6)
        Hükümet, askere hayat verdiği andan itibaren yaşamsal rızık kotasını tahsis eder.
        """
        tahsisat = asker_sayisi * 100.0 * self.cömertlik_katsayisi
        self.garanti_edilen_riztan_kalan = max(0.0, self.garanti_edilen_riztan_kalan - tahsisat)
        return tahsisat

    def halk_et(self, tohum_sayisi: int, toprak_kalitesi: float, sukur_bereketi: float = 1.0) -> float:
        """
        Kesb-i Kul vs Halk-ı Hak ayrımı:
        İnsan sadece tohumu toprağa atar (Kesb).
        Tohumun içindeki DNA'yı çalıştıran, başak haline getiren Hükümet'tir (Halk).
        1 tohumdan 100 ila 700 dane yaratılır (Bakara, 261).
        Şükür ve infak bereketi hasılatı daha da artırır (İbrahim, 7).
        """
        if tohum_sayisi <= 0:
            return 0.0

        bereket_carpani = 70.0 * self.kozmik_kaynak.toprak_bereketi * toprak_kalitesi * sukur_bereketi
        hasil_olan_bugday = tohum_sayisi * bereket_carpani
        self.toplam_halk_edilen_enerji += hasil_olan_bugday
        return hasil_olan_bugday

    def mahsulu_kaydet(self, miktar: float) -> None:
        """Ofiste tohumdan biten mahsulü Halk bilançosuna işler (başağı yaratan Hükümet'tir)."""
        if miktar > 0:
            self.toplam_halk_edilen_enerji += miktar

    def durum_raporu(self) -> Dict[str, Any]:
        return {
            "cömertlik_katsayisi": self.cömertlik_katsayisi,
            "gunes_enerjisi": round(self.kozmik_kaynak.gunes_enerjisi, 2),
            "yagmur_kargosu": round(self.kozmik_kaynak.yagmur_kargosu, 2),
            "toprak_bereketi": round(self.kozmik_kaynak.toprak_bereketi, 2),
            "toplam_halk_edilen": round(self.toplam_halk_edilen_enerji, 2),
        }
