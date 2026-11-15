"""JSON deney yapılandırması ve katı alan doğrulaması."""

import json
import math
from dataclasses import replace

from .ontology.archetypes import FelsefiStrateji, STRATEJI_PARAMETRELERI, arketip_getir


def _benzersiz_alanlar(ciftler):
    sonuc = {}
    for anahtar, deger in ciftler:
        if anahtar in sonuc:
            raise ValueError(f"Yinelenen alan: {anahtar}")
        sonuc[anahtar] = deger
    return sonuc


def deney_yukle(yol):
    """Yapılandırmayı doğrular; stratejileri bağımsız örneklere dönüştürür."""
    with open(yol, encoding="utf-8") as dosya:
        veri = json.load(dosya, object_pairs_hook=_benzersiz_alanlar)
    if not isinstance(veri, dict):
        raise ValueError("Yapılandırma bir JSON nesnesi olmalıdır.")
    bilinmeyen = set(veri) - {"steps", "seed", "baslangic_tarla", "comertlik", "archetypes"}
    if bilinmeyen:
        raise ValueError("Bilinmeyen alan: " + ", ".join(sorted(bilinmeyen)))
    for alan in ("steps", "seed"):
        if alan in veri and (type(veri[alan]) is not int or (alan == "steps" and veri[alan] <= 0)):
            raise ValueError(f"{alan} " + ("pozitif " if alan == "steps" else "") + "tam sayı olmalıdır.")
    for alan in ("baslangic_tarla", "comertlik"):
        if alan in veri:
            d = veri[alan]
            if (type(d) not in (int, float) or not math.isfinite(d)
                    or d < 0 or (alan == "comertlik" and d == 0)):
                raise ValueError(f"Geçersiz {alan}: sonlu " + ("pozitif" if alan == "comertlik" else "negatif olmayan") + " sayı bekleniyor.")
    if "archetypes" in veri:
        liste = veri["archetypes"]
        if not isinstance(liste, list) or not liste:
            raise ValueError("archetypes boş olmayan bir liste olmalıdır.")
        stratejiler = []
        for oge in liste:
            if isinstance(oge, str):
                strateji = arketip_getir(oge)
            elif isinstance(oge, dict):
                bilinmeyen = set(oge) - {"ad", "tip"} - set(STRATEJI_PARAMETRELERI)
                if bilinmeyen:
                    raise ValueError("Bilinmeyen arketip alanı: " + ", ".join(sorted(bilinmeyen)))
                if "ad" in oge and (not isinstance(oge["ad"], str) or not oge["ad"].strip()):
                    raise ValueError("ad boş olmayan metin olmalıdır.")
                if "tip" in oge:
                    if not isinstance(oge["tip"], str):
                        raise ValueError("tip metin olmalıdır.")
                    if set(oge) & set(STRATEJI_PARAMETRELERI):
                        raise ValueError("tip ile özel parametreler birlikte kullanılamaz.")
                    strateji = arketip_getir(oge["tip"])
                else:
                    temel = FelsefiStrateji.itidal()
                    params = {p: oge.get(p, getattr(temel, p)) for p in STRATEJI_PARAMETRELERI}
                    if any(type(d) not in (int, float) for d in params.values()):
                        raise ValueError("Özel parametreler sayı olmalıdır.")
                    strateji = FelsefiStrateji.ozel(**params)
                strateji = replace(strateji, ad=oge.get("ad", strateji.ad).strip())
            else:
                raise ValueError("Arketip adı veya nesnesi bekleniyor.")
            stratejiler.append(strateji)
        adlar = [s.ad for s in stratejiler]
        if len(adlar) != len(set(adlar)):
            raise ValueError("Arketip adları benzersiz olmalıdır.")
        veri["archetypes"] = stratejiler
    return veri
