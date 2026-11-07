"""
Esbab (Sebepler) Perdesi Ontolojisi
====================================

"Esbab bir perdedir; aklın nazarında kudretin izzetini muhafaza eder."
- Bediüzzaman Said Nursi

Neden ekmek gökten hazır, pişmiş olarak düşmez?
Eğer ekmek doğrudan gökten askerin ağzına inseydi:
1. İnsanın zihni, bedeni ve aklı atalete gömülür, fonksiyonlarını yitirirdi.
2. Ziraat, lojistik, fizik, kimya, mühendislik gibi medeniyet ilimleri doğmazdı.
3. İnsan hayatın lezzetini ve meşguliyet eğlencesini tadamadan 'hareketli bir ölü' (mevt-i müteharrik) olurdu.

Esbab Perdesi; Kudret ile insan arasına konulmuş bir 'oyun alanı', bir 'mesai tahtası'dır.
"""

import random
from dataclasses import dataclass
from typing import Dict, Any, Optional


@dataclass
class DogalDongu:
    """Doğal döngülerin anlık durumu."""
    sicaklik: float = 22.0          # Derece Celsius
    nem: float = 55.0               # Yüzde (%)
    toprak_nemliliği: float = 60.0  # Yüzde (%)
    ruzgar_hizi: float = 12.0       # km/s (değirmenler için rüzgar gücü)
    mevsim_adi: str = "Bahar"


class EsbabPerdesi:
    """
    Fiziksel kanunları ve sebepler zincirini idare eden simülasyon katmanı.
    İnsana 'ben yapıyorum' zannını veren, fakat arka planında Hükümet'in
    kanunlarını işleten illüzyon ve nedensellik mekanizması.
    """

    TABAN_RUZGAR_HIZI = 12.0

    def __init__(self, tohum: Optional[int] = None):
        """
        tohum: Verilirse rüzgar ve sıcaklığa tekrarlanabilir stokastik dalgalanma eklenir.
        None ise döngüler tamamen deterministiktir.
        """
        self.dongu = DogalDongu()
        self.tick_sayaci = 0
        self.perde_seffafligi = 0.5  # 0.0: Tam esbaba tapma (şirk), 1.0: Tevhid şuuru (Halk'ı görme)
        self.tohum = tohum
        self._rng = random.Random(tohum) if tohum is not None else None

    def adim_ilerle(self, mevsim_indeksi: float) -> DogalDongu:
        """
        Zaman ilerledikçe doğal şartları dönüştürür.
        mevsim_indeksi: 0.0 - 1.0 arasında yıllık döngü.
        """
        self.tick_sayaci += 1
        
        # 4 mevsim geçişi
        if 0.0 <= mevsim_indeksi < 0.25:
            self.dongu.mevsim_adi = "İlkbahar (Ekim Zamanı)"
            self.dongu.sicaklik = 15.0 + 8.0 * (mevsim_indeksi / 0.25)
            self.dongu.nem = 65.0
            self.dongu.toprak_nemliliği = 75.0
        elif 0.25 <= mevsim_indeksi < 0.50:
            self.dongu.mevsim_adi = "Yaz (Hasat ve Pişirme Zamanı)"
            self.dongu.sicaklik = 25.0 + 10.0 * ((mevsim_indeksi - 0.25) / 0.25)
            self.dongu.nem = 40.0
            self.dongu.toprak_nemliliği = 40.0
        elif 0.50 <= mevsim_indeksi < 0.75:
            self.dongu.mevsim_adi = "Sonbahar (Depolama ve Ambar)"
            self.dongu.sicaklik = 20.0 - 10.0 * ((mevsim_indeksi - 0.50) / 0.25)
            self.dongu.nem = 70.0
            self.dongu.toprak_nemliliği = 60.0
        else:
            self.dongu.mevsim_adi = "Kış (İstirahat ve Tefekkür)"
            self.dongu.sicaklik = 5.0 - 5.0 * ((mevsim_indeksi - 0.75) / 0.25)
            self.dongu.nem = 80.0
            self.dongu.toprak_nemliliği = 85.0

        if self._rng is not None:
            self._stokastik_dalgalanma_uygula()
        else:
            self.dongu.ruzgar_hizi = self.TABAN_RUZGAR_HIZI

        return self.dongu

    def _stokastik_dalgalanma_uygula(self) -> None:
        """Hava şartlarına tekrarlanabilir (tohumlu) rastlantısal sapmalar ekler."""
        self.dongu.ruzgar_hizi = max(0.0, min(30.0, self._rng.gauss(self.TABAN_RUZGAR_HIZI, 4.0)))
        self.dongu.sicaklik += self._rng.uniform(-2.0, 2.0)
        self.dongu.nem = max(0.0, min(100.0, self.dongu.nem + self._rng.uniform(-5.0, 5.0)))

    def degirmen_verimi(self) -> float:
        """Rüzgar ve akarsu sebepleri değirmenin çalışma verimini tayin eder."""
        return max(0.5, min(1.5, self.dongu.ruzgar_hizi / 10.0))

    def durum_raporu(self) -> Dict[str, Any]:
        return {
            "mevsim": self.dongu.mevsim_adi,
            "sicaklik": round(self.dongu.sicaklik, 1),
            "nem": round(self.dongu.nem, 1),
            "toprak_nemliligi": round(self.dongu.toprak_nemliliği, 1),
            "ruzgar_hizi": round(self.dongu.ruzgar_hizi, 1),
            "degirmen_verimi": round(self.degirmen_verimi(), 2),
        }
