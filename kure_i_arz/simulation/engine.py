"""
Simülasyon Motoru (Küre-i Arz Simülatörü)
========================================

Hükümet, Esbab, Küre-i Arz Ofisi ve Asker Ajanlarını
zaman döngüsü içerisinde senkronize eden ana orkestrasyon motoru.
"""

from typing import List, Dict, Any, Optional
from dataclasses import dataclass, field
import json

from ..ontology.hukumet import Hukumet
from ..ontology.esbab import EsbabPerdesi
from ..ontology.ofis import KureIArzOfisi
from ..ontology.asker import AskerAgent
from ..ontology.archetypes import FelsefiStrateji, StratejiTipi
from .metrics import OntolojikMetrikler
from .active_inference import AktifInferenceModeli


@dataclass
class ZamanAdimiKaydi:
    adim: int
    mevsim: str
    sicaklik: float
    tarla_rezervi: float
    sofra_ekmek: float
    infak_havuzu: float
    toplam_israf_telef: float
    asker_raporlari: List[Dict[str, Any]]
    kesb_vs_halk: Dict[str, float]
    aktif_inference: Dict[str, Any]
    toplumsal_metrikler: Dict[str, Any]
    olay_notlari: List[str]


class KureSimulasyonMotoru:
    """
    Küre-i Arz Ofisi çok etmenli simülasyon motoru.
    """

    def __init__(
        self,
        askerler: Optional[List[AskerAgent]] = None,
        baslangic_tarla: float = 1200.0,
        cömertlik: float = 1.0,
    ):
        self.hukumet = Hukumet(cömertlik_katsayisi=cömertlik)
        self.esbab = EsbabPerdesi()
        self.ofis = KureIArzOfisi(baslangic_rezervi=baslangic_tarla)
        
        # Eğer ajan verilmediyse varsayılan olarak 3 arketip oluştur
        if askerler is None:
            self.askerler = [
                AskerAgent("Zeyd (Atalet)", FelsefiStrateji.atalet_cebriye()),
                AskerAgent("Amr (Hırs)", FelsefiStrateji.hirs_mutezile()),
                AskerAgent("Salih (İtidal)", FelsefiStrateji.itidal()),
            ]
        else:
            self.askerler = askerler

        self.aktif_inference_modelleri = {
            asker.ad: AktifInferenceModeli() for asker in self.askerler
        }

        self.adim = 0
        self.gecmis: List[ZamanAdimiKaydi] = []
        self.toplam_kesb = 0.0

    def tek_adim_ilerlet(self) -> ZamanAdimiKaydi:
        """
        Simülasyonu 1 zaman adımı ilerletir.
        1 yıl = 40 adım kabul edilir (her mevsim 10 adım).
        """
        self.adim += 1
        mevsim_indeksi = (self.adim % 40) / 40.0
        olay_notlari: List[str] = []

        # 1. Hükümet kozmik döngüyü ve rahmeti sevk eder
        self.hukumet.kozmik_cevrimi_besle(mevsim_indeksi)
        self.hukumet.riziki_garanti_et(len(self.askerler))

        # 2. Esbab perdesi fiziksel şartları günceller
        dogal_dongu = self.esbab.adim_ilerle(mevsim_indeksi)
        degirmen_verimi = self.esbab.degirmen_verimi()
        toprak_kalitesi = self.hukumet.kozmik_kaynak.toprak_bereketi

        # 3. Askerler sırayla karar alır ve eyleme geçer
        asker_raporlari = []
        adimlik_kesb = 0.0
        ai_raporlari = {}

        for asker in self.askerler:
            onceki_kesb = asker.durum.toplam_kesb
            eylem_notu = asker.adim_at(self.ofis, degirmen_verimi, toprak_kalitesi)
            fark_kesb = asker.durum.toplam_kesb - onceki_kesb
            adimlik_kesb += fark_kesb

            # Aktif inferans modelini güncelle
            ai_model = self.aktif_inference_modelleri[asker.ad]
            ai_model.guncelle(fark_kesb, asker.durum.atalet_azabi, asker.strateji.tevekkul_derecesi)
            ai_raporlari[asker.ad] = ai_model.durum_raporu()

            rapor = asker.durum_raporu()
            rapor["aktif_inference"] = ai_raporlari[asker.ad]
            asker_raporlari.append(rapor)

            olay_notlari.append(f"[{asker.ad}] {eylem_notu}")

        self.toplam_kesb += adimlik_kesb

        # 4. Ofis seviyesinde entropik bozulma ve israf kontrolü
        adimlik_ziyan = self.ofis.entropik_bozulma_adimi()
        if adimlik_ziyan > 0.05:
            olay_notlari.append(f"[İsraf & Zeval Uyarısı] Bekleyen erzakta {adimlik_ziyan:.1f} birim bayatlama ve ziyan tespit edildi.")

        # 5. Toplumsal metrikler: İnfak bereketi ve Gini eşitsizlik analizi
        toplam_infak = sum(a.durum.infak_edilen_ekmek for a in self.askerler)
        toplam_tuketim = sum(a.durum.tuketilen_ekmek for a in self.askerler)
        bereket_raporu = OntolojikMetrikler.bereket_ve_infak_indeksi(toplam_infak, toplam_tuketim)
        gini_skoru = OntolojikMetrikler.gini_esitsizlik_katsayisi([a.durum.tuketilen_ekmek for a in self.askerler])

        # Bereket çarpanı Hükümet'in cömertliğine pozitif yansır
        self.hukumet.cömertlik_katsayisi = min(2.0, 1.0 + (bereket_raporu["bereket_carpani"] - 1.0) * 0.5)

        # 6. Ontolojik analiz: Kesb vs Halk oranı
        kesb_vs_halk = OntolojikMetrikler.kesb_vs_halk_analizi(
            self.toplam_kesb, self.hukumet.toplam_halk_edilen_enerji
        )

        toplumsal_analiz = {
            "bereket": bereket_raporu,
            "gini_esitsizlik": gini_skoru,
            "toplam_infak": round(toplam_infak, 1),
            "toplam_israf": round(self.ofis.lojistik.toplam_israf_telef, 1),
        }

        kayit = ZamanAdimiKaydi(
            adim=self.adim,
            mevsim=dogal_dongu.mevsim_adi,
            sicaklik=dogal_dongu.sicaklik,
            tarla_rezervi=self.ofis.lojistik.tarla_rezervi,
            sofra_ekmek=self.ofis.lojistik.sofra_ekmek,
            infak_havuzu=self.ofis.lojistik.infak_havuzu,
            toplam_israf_telef=self.ofis.lojistik.toplam_israf_telef,
            asker_raporlari=asker_raporlari,
            kesb_vs_halk=kesb_vs_halk,
            aktif_inference=ai_raporlari,
            toplumsal_metrikler=toplumsal_analiz,
            olay_notlari=olay_notlari,
        )

        self.gecmis.append(kayit)
        return kayit

    def calistir(self, adim_sayisi: int = 40) -> List[ZamanAdimiKaydi]:
        """Belirtilen adım sayısı kadar simülasyonu çalıştırır."""
        yeni_kayitlar = []
        for _ in range(adim_sayisi):
            kayit = self.tek_adim_ilerlet()
            yeni_kayitlar.append(kayit)
        return yeni_kayitlar

    def ozet_rapor(self) -> Dict[str, Any]:
        """Tüm simülasyonun kümülatif varoluşsal bilançosu."""
        return {
            "toplam_adim": self.adim,
            "hukumet_halk_edilen_enerji": round(self.hukumet.toplam_halk_edilen_enerji, 1),
            "askerlerin_toplam_kesbi": round(self.toplam_kesb, 1),
            "kesb_yuzdesi": OntolojikMetrikler.kesb_vs_halk_analizi(
                self.toplam_kesb, self.hukumet.toplam_halk_edilen_enerji
            )["kul_kesb_yuzdesi"],
            "ofis_stoklari": self.ofis.durum_raporu(),
            "asker_durumlari": [a.durum_raporu() for a in self.askerler],
        }

    def json_export(self) -> str:
        """Web arayüzü ve görselleştirme için simülasyon verisini dışa aktarır."""
        return json.dumps(self.ozet_rapor(), indent=2, ensure_ascii=False)
