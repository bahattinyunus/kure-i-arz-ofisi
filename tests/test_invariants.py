import math

import pytest

from kure_i_arz.ontology import AskerAgent, FelsefiStrateji
from kure_i_arz.simulation import KureSimulasyonMotoru, MAKS_SERBEST_ENERJI

ARKETIPLER = [
    FelsefiStrateji.atalet_cebriye,
    FelsefiStrateji.hirs_mutezile,
    FelsefiStrateji.itidal,
    FelsefiStrateji.istifci_karun,
    FelsefiStrateji.infak_ve_sukr,
]

SINIRLI_ALANLAR = ["canlilik", "atalet_azabi", "mesguliyet_nesesi", "kaygi_seviyesi", "huzur_skoru"]


def bes_arketipli_motor(**kwargs):
    askerler = [AskerAgent(f"Asker-{i}", fabrika()) for i, fabrika in enumerate(ARKETIPLER)]
    return KureSimulasyonMotoru(askerler=askerler, **kwargs)


@pytest.mark.parametrize("tohum", [None, 0, 42])
def test_uzun_kosuda_tum_durumlar_sinirlar_icinde(tohum):
    motor = bes_arketipli_motor(baslangic_tarla=2000.0, tohum=tohum)
    for kayit in motor.calistir(400):
        for rapor in kayit.asker_raporlari:
            for alan in SINIRLI_ALANLAR:
                assert 0.0 <= rapor[alan] <= 100.0, (kayit.adim, rapor["ad"], alan, rapor[alan])
            fe = rapor["aktif_inference"]["serbest_enerji_F"]
            assert 0.0 < fe <= MAKS_SERBEST_ENERJI
            assert math.isfinite(fe)


@pytest.mark.parametrize("tohum", [None, 3])
def test_ofis_stoklari_asla_negatif_olmaz(tohum):
    motor = bes_arketipli_motor(baslangic_tarla=300.0, tohum=tohum)
    motor.calistir(300)
    for alan, deger in motor.ofis.durum_raporu().items():
        assert deger >= 0.0, alan


def test_kesb_ve_halk_monoton_artar():
    motor = KureSimulasyonMotoru()
    onceki_kesb, onceki_halk = 0.0, 0.0
    for _ in range(80):
        motor.tek_adim_ilerlet()
        assert motor.toplam_kesb >= onceki_kesb
        assert motor.hukumet.toplam_halk_edilen_enerji > onceki_halk
        onceki_kesb = motor.toplam_kesb
        onceki_halk = motor.hukumet.toplam_halk_edilen_enerji


def test_tohum_ekimi_halk_bilancosuna_islenir():
    salih = AskerAgent("Salih", FelsefiStrateji.itidal())
    motor = KureSimulasyonMotoru(askerler=[salih], baslangic_tarla=0.0)
    halk_oncesi = motor.hukumet.toplam_halk_edilen_enerji
    motor.tek_adim_ilerlet()
    kozmik = motor.hukumet.toplam_halk_edilen_enerji - halk_oncesi
    assert motor.ofis.toplam_halk_edilen_mahsul > 0
    assert kozmik > motor.ofis.toplam_halk_edilen_mahsul


def test_atalet_ehlinin_serbest_enerjisi_tavanda_doyar():
    zeyd = AskerAgent("Zeyd", FelsefiStrateji.atalet_cebriye())
    motor = KureSimulasyonMotoru(askerler=[zeyd])
    motor.calistir(500)
    assert motor.aktif_inference_modelleri["Zeyd"].durum.variational_free_energy == MAKS_SERBEST_ENERJI


def test_itidal_ve_infak_atalet_ve_istifciligi_yener():
    motor = bes_arketipli_motor(baslangic_tarla=2000.0)
    motor.calistir(60)
    huzur = {a.strateji.tip.value: a.durum.huzur_skoru for a in motor.askerler}
    for kazanan in ("itidal_say_ve_tevekkul", "infak_ve_sukr"):
        for kaybeden in ("atalet_cebriye", "istifci_karun"):
            assert huzur[kazanan] > huzur[kaybeden]
