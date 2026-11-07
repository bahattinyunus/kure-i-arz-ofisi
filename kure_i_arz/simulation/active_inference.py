"""
Aktif İnference (Aktif Çıkarım) ve Meşguliyet Modeli
===================================================

Bilişsel Bilim ve Serbest Enerji Prensibi (Karl Friston) perspektifinden:
Canlı organizmalar, içsel entropilerini ve tahmin hatalarını (Variational Free Energy)
minimize ederek hayatta kalırlar.

Eğer bir insan eylemsiz kalırsa (Atalet / Sensory Deprivation):
- Çevreyle etkileşim durur, sensory feedback kesilir.
- İçsel üretici model (generative model) hiper-belirsizliğe girer.
- Serbest Enerji (Free Energy) patlar -> Depresyon, varoluşsal anksiyete, mevt-i müteharrik.

Sa'y (Çalışma / Meşguliyet) ise aktif bir çıkarım (active inference) döngüsüdür:
- Buğdayı taşırken dokunma duyusu, öğütürken ses, pişirirken koku...
- Beyin sürekli tahmin doğrulaması yapar (epistemic & pragmatic foraging).
- Bu yüzden çalışma 'azap' değil, fıtri bir 'eğlence' ve 'terapi'dir!
"""

import math
from dataclasses import dataclass
from typing import Dict, Any

MAKS_SERBEST_ENERJI = 25.0
MIN_SERBEST_ENERJI = 0.1


@dataclass
class SerbestEnerjiDurumu:
    variational_free_energy: float = 2.0  # F = Complexity - Accuracy
    epistemik_doyum: float = 50.0          # Öğrenme, keşfetme, beceri geliştirme
    tahmin_hatasi: float = 0.5            # Beklenen ile gerçekleşen farkı


class AktifInferenceModeli:
    """
    İnsanın zihinsel motorunun eylem ve algı döngüsüyle entropiyi yenmesi.
    """

    def __init__(self, taban_hassasiyet: float = 1.0):
        self.taban_hassasiyet = taban_hassasiyet
        self.durum = SerbestEnerjiDurumu()

    def guncelle(self, yapilan_kesb: float, atalet_seviyesi: float, tevekkul: float) -> SerbestEnerjiDurumu:
        """
        Her simülasyon adımında serbest enerjiyi ve bilişsel yükü günceller.
        """
        # Eylem yapıldıkça tahmin hatası ve serbest enerji minimize edilir
        if yapilan_kesb > 0.0:
            # Aktif inferans başarılı: çevreyle etkileşim var
            eylem_etkisi = math.log1p(yapilan_kesb)
            self.durum.tahmin_hatasi = max(0.05, 0.8 / (1.0 + eylem_etkisi * 0.5))
            self.durum.epistemik_doyum = min(100.0, self.durum.epistemik_doyum + eylem_etkisi * 4.0)
            
            # Serbest enerji düşer (zihin berraklaşır, flow state)
            kompleksite = 1.5 * (1.0 - tevekkul * 0.7)  # Tevekkül zihinsel yükü azaltır
            dogruluk = 3.0 / (1.0 + self.durum.tahmin_hatasi)
            self.durum.variational_free_energy = max(MIN_SERBEST_ENERJI, round(kompleksite + self.durum.tahmin_hatasi * 2.0 - dogruluk * 0.3, 3))
        else:
            # Atalet durumu: Duyusal girdi yok, içsel model belirsizlikten çöker
            self.durum.tahmin_hatasi = min(5.0, self.durum.tahmin_hatasi + 0.3 * (atalet_seviyesi / 20.0))
            self.durum.epistemik_doyum = max(0.0, self.durum.epistemik_doyum - 3.0)
            
            # Serbest enerji patlaması (varoluşsal sıkıntı); biyolojik doyma sınırıyla kırpılır
            artis = 0.8 * (1.0 + atalet_seviyesi / 25.0)
            self.durum.variational_free_energy = round(
                min(MAKS_SERBEST_ENERJI, self.durum.variational_free_energy + artis), 3
            )

        return self.durum

    def durum_raporu(self) -> Dict[str, Any]:
        return {
            "serbest_enerji_F": self.durum.variational_free_energy,
            "epistemik_doyum": round(self.durum.epistemik_doyum, 1),
            "tahmin_hatasi": round(self.durum.tahmin_hatasi, 3),
        }
