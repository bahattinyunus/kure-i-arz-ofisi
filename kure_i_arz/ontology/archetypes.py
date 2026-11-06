"""
Felsefi Stratejiler ve Karakter Arketipleri
===========================================

Küre-i Arz Ofisinde askerin takınabileceği 3 temel varoluşsal tutum:

1. ATALET_CEBRIYE (Eylemsizlik / Tembel Tevekkül):
   'Nasıl olsa Hükümet erzakı yarattı, ben niye yorulayım?'
   Sonuç: Entropi patlaması, can sıkıntısı, ruhsal çürüme (mevt-i müteharrik).

2. HIRS_MUTEZILE (Şirk-i Esbab / Kendi Kendini Yaratma İllüzyonu):
   'Ekmek benim gücümle var oldu, ben kazanmazsam açlıktan ölürüm!'
   Sonuç: Aşırı stres, varoluşsal kaygı (anxiety), tükenmişlik (burnout).

3. ITIDAL_SAY_VE_TEVEKKUL (Sünnetullah / Ehl-i Sünnet & Tasavvuf Dengesi):
   'Tohumu atmak, un yapmak benim vazifem ve eğlencem; tohumu buğday yapmak
    ve rızkı yaratmak Hükümetin lütfudur. Deveyi bağlarım, tevekkül ederim.'
   Sonuç: Yüksek canlılık, huzur, dengeli meşguliyet, sıfır varoluşsal kaygı.
"""

from enum import Enum
from dataclasses import dataclass


class StratejiTipi(Enum):
    ATALET_CEBRIYE = "atalet_cebriye"
    HIRS_MUTEZILE = "hirs_mutezile"
    ITIDAL_SAY_VE_TEVEKKUL = "itidal_say_ve_tevekkul"


@dataclass
class FelsefiStrateji:
    tip: StratejiTipi
    ad: str
    aciklama: str
    calisma_istegi: float      # [0.0 - 1.0] Emek verme motivasyonu
    tevekkul_derecesi: float   # [0.0 - 1.0] Hükümete güven
    esbab_bagliligi: float     # [0.0 - 1.0] Sebepleri kutsama derecesi
    kaygi_egilimi: float       # [0.0 - 1.0] Varoluşsal endişe katsayısı

    @classmethod
    def atalet_cebriye(cls) -> "FelsefiStrateji":
        return cls(
            tip=StratejiTipi.ATALET_CEBRIYE,
            ad="Atalet & Tembel Tevekkül (Cebriye)",
            aciklama="Sebepleri reddeder, çalışmaz. Erzakın ayağına gelmesini bekler.",
            calisma_istegi=0.05,
            tevekkul_derecesi=0.95,
            esbab_bagliligi=0.05,
            kaygi_egilimi=0.85,  # Hareketsizlikten doğan içsel buhran ve adem azabı
        )

    @classmethod
    def hirs_mutezile(cls) -> "FelsefiStrateji":
        return cls(
            tip=StratejiTipi.HIRS_MUTEZILE,
            ad="Hırs & Şirk-i Esbab (Mutezile / Materyalizm)",
            aciklama="Rızkı sadece kendi emeğiyle yarattığını zanneder. Aşırı çalışır, aşırı kaygılanır.",
            calisma_istegi=1.0,
            tevekkul_derecesi=0.05,
            esbab_bagliligi=0.98,
            kaygi_egilimi=0.95,  # Kainatın tüm yükünü omzuna alma anksiyetesi
        )

    @classmethod
    def itidal(cls) -> "FelsefiStrateji":
        return cls(
            tip=StratejiTipi.ITIDAL_SAY_VE_TEVEKKUL,
            ad="İtidal, Sa'y & Hakiki Tevekkül (Sünnetullah)",
            aciklama="Kesb kuldan, Halk Hak'tan. İşi eğlence ve meşguliyet olarak yapar, tevekkülle huzur bulur.",
            calisma_istegi=0.80,
            tevekkul_derecesi=0.90,
            esbab_bagliligi=0.50,
            kaygi_egilimi=0.10,  # Huzurlu, meşgul, dinç
        )
