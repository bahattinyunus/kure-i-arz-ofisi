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
    ISTIFCI_KARUN = "istifci_karun"
    INFAK_VE_SUKR = "infak_ve_sukr"


@dataclass
class FelsefiStrateji:
    tip: StratejiTipi
    ad: str
    aciklama: str
    calisma_istegi: float      # [0.0 - 1.0] Emek verme motivasyonu
    tevekkul_derecesi: float   # [0.0 - 1.0] Hükümete güven
    esbab_bagliligi: float     # [0.0 - 1.0] Sebepleri kutsama derecesi
    kaygi_egilimi: float       # [0.0 - 1.0] Varoluşsal endişe katsayısı
    infak_orani: float = 0.0   # [0.0 - 1.0] Paylaşma ve diğerkamlık katsayısı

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
            infak_orani=0.0,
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
            infak_orani=0.0,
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
            infak_orani=0.15,
        )

    @classmethod
    def istifci_karun(cls) -> "FelsefiStrateji":
        return cls(
            tip=StratejiTipi.ISTIFCI_KARUN,
            ad="İstifçilik & Tekasür (Karun Paradigması)",
            aciklama="Rızkı sadece kendi mülkü sanır; aşırı biriktirir, paylaşmaz. Erzakı çürür, yalnızlık ve kaygı tavan yapar.",
            calisma_istegi=0.95,
            tevekkul_derecesi=0.0,
            esbab_bagliligi=1.0,
            kaygi_egilimi=0.90,
            infak_orani=0.0,
        )

    @classmethod
    def infak_ve_sukr(cls) -> "FelsefiStrateji":
        return cls(
            tip=StratejiTipi.INFAK_VE_SUKR,
            ad="İnfak, Şükür & Fütüvvet (Şakir Paradigması)",
            aciklama="Rızkı emanet bilir. Kendi ihtiyacını karşılar, fazlasını diğer askerlerle paylaşır. Bereket ve sekinesi zirvededir.",
            calisma_istegi=0.85,
            tevekkul_derecesi=0.98,
            esbab_bagliligi=0.40,
            kaygi_egilimi=0.02,
            infak_orani=0.40,
        )
