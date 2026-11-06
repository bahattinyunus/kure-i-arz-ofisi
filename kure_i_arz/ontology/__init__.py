"""
Ontoloji Modülleri:
- Hukumet: Rezzak-ı Mutlak, Hayat Verici ve Kozmik Kaynak
- EsbabPerdesi: Sebepler dünyası, fiziksel ve biyolojik döngüler
- KureIArzOfisi: Biyosferik erzak ambarı, işleme ve lojistik istasyonları
- AskerAgent: İnsan, sa'y ve kesb uç birimi (edge agent)
- Archetype: Atalet (Cebriye), Hırs (Mutezile), İtidal (Sünnetullah)
"""

from .hukumet import Hukumet, KozmikKaynak
from .esbab import EsbabPerdesi, DogalDongu
from .ofis import KureIArzOfisi, ErzakTuru, ErzakPartisi, LojistikDurumu
from .asker import AskerAgent, GorevAsamasi
from .archetypes import FelsefiStrateji, StratejiTipi

__all__ = [
    "Hukumet",
    "KozmikKaynak",
    "EsbabPerdesi",
    "DogalDongu",
    "KureIArzOfisi",
    "ErzakTuru",
    "ErzakPartisi",
    "LojistikDurumu",
    "AskerAgent",
    "GorevAsamasi",
    "FelsefiStrateji",
    "StratejiTipi",
]
