"""Çoklu tohum deneyleri ve tek parametre duyarlılık analizi."""

import math
import statistics
from dataclasses import replace
from typing import Dict, List

from ..ontology.archetypes import FelsefiStrateji, StratejiTipi, STRATEJI_PARAMETRELERI
from ..ontology.asker import AskerAgent
from .engine import KureSimulasyonMotoru
from .metrics import OntolojikMetrikler


def son_metrikler(motor: KureSimulasyonMotoru, asker: AskerAgent) -> Dict[str, float]:
    """Turnuva ile aynı varoluş skorunu ve son ajan metriklerini döndürür."""
    durum = asker.durum
    enerji = motor.aktif_inference_modelleri[asker.ad].durum.variational_free_energy
    return {
        "varolus_skoru": OntolojikMetrikler.varolus_kalite_skoru(
            durum.canlilik, durum.huzur_skoru, enerji, durum.atalet_azabi),
        "canlilik": durum.canlilik,
        "huzur": durum.huzur_skoru,
        "serbest_enerji": enerji,
        "kesb": durum.toplam_kesb,
    }


def istatistik_ozeti(degerler: List[float]) -> dict:
    """Örneklem standart sapması ve normal yaklaşımla %95 ortalama güven aralığı.

    Tek gözlemde sapma ve güven aralığı genişliği sıfır kabul edilir.
    """
    if not degerler:
        raise ValueError("En az bir gözlem gereklidir.")
    ortalama = statistics.mean(degerler)
    sapma = statistics.stdev(degerler) if len(degerler) > 1 else 0.0
    pay = 1.96 * sapma / math.sqrt(len(degerler))
    return {"mean": ortalama, "std": sapma, "min": min(degerler),
            "max": max(degerler), "ci95": [ortalama - pay, ortalama + pay]}


def monte_carlo(stratejiler: List[FelsefiStrateji], tekrar: int = 100,
                adim_sayisi: int = 40, tohum: int = 42,
                baslangic_tarla: float = 2000.0, comertlik: float = 1.0) -> List[dict]:
    """Her tekrarda aynı topluluğu tohum + tekrar indeksi ile çalıştırır."""
    if not stratejiler:
        raise ValueError("En az bir strateji gereklidir.")
    if not isinstance(tekrar, int) or tekrar <= 0:
        raise ValueError("tekrar pozitif tam sayı olmalıdır.")
    if not isinstance(adim_sayisi, int) or adim_sayisi <= 0:
        raise ValueError("adim_sayisi pozitif tam sayı olmalıdır.")
    gozlemler = [[] for _ in stratejiler]
    for indeks in range(tekrar):
        askerler = [AskerAgent(str(i), replace(s)) for i, s in enumerate(stratejiler)]
        motor = KureSimulasyonMotoru(askerler=askerler, baslangic_tarla=baslangic_tarla,
                                    cömertlik=comertlik, tohum=tohum + indeks)
        motor.calistir(adim_sayisi)
        for i, asker in enumerate(askerler):
            gozlemler[i].append(son_metrikler(motor, asker))
    return [
        {"arketip": s.tip.value, "ad": s.ad, "runs": tekrar,
         "metrikler": {k: istatistik_ozeti([g[k] for g in gozlem]) for k in gozlem[0]}}
        for s, gozlem in zip(stratejiler, gozlemler)
    ]


def parametre_taramasi(temel: FelsefiStrateji, parametre: str,
                       degerler: List[float], adim_sayisi: int = 40,
                       tohum: int = 42) -> dict:
    """Her değeri ayrı dünyada aynı tohumla karşılaştırır; eşitlikte ilkini seçer."""
    if parametre not in STRATEJI_PARAMETRELERI:
        raise ValueError("Geçerli parametreler: " + ", ".join(STRATEJI_PARAMETRELERI))
    if not degerler:
        raise ValueError("En az bir parametre değeri gereklidir.")
    stratejiler = [replace(temel, tip=StratejiTipi.PARAMETRIK, **{parametre: d}) for d in degerler]
    sonuclar = []
    for deger, strateji in zip(degerler, stratejiler):
        rapor = monte_carlo([strateji], 1, adim_sayisi, tohum)[0]
        sonuclar.append({"deger": deger, "metrikler": {
            k: v["mean"] for k, v in rapor["metrikler"].items()}})
    en_iyi = max(sonuclar, key=lambda s: s["metrikler"]["varolus_skoru"])
    return {"parametre": parametre, "sonuclar": sonuclar, "optimum": en_iyi["deger"]}
