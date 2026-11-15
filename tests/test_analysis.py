import math
import hashlib
from dataclasses import replace

import pytest

from kure_i_arz.ontology.archetypes import (
    ARKETIPLER, STRATEJI_PARAMETRELERI, FelsefiStrateji, StratejiTipi, arketip_getir,
)
from kure_i_arz.ontology.asker import AskerAgent
from kure_i_arz.ontology.ofis import KureIArzOfisi
from kure_i_arz.simulation import KureSimulasyonMotoru, monte_carlo, parametre_taramasi, istatistik_ozeti


def test_arketip_kaydi():
    assert len(ARKETIPLER) == 5
    for ad in ARKETIPLER:
        assert arketip_getir(ad) == arketip_getir(ad)
        assert arketip_getir(ad) is not arketip_getir(ad)
    assert arketip_getir("istifci") == arketip_getir("karun")
    assert arketip_getir("sukr") == arketip_getir("infak")
    with pytest.raises(ValueError, match="atalet, hirs, itidal, karun, infak"):
        arketip_getir("yok")


def test_ozel_strateji():
    s = FelsefiStrateji.ozel(0, 1, 0.5, 0.25, 0.75)
    assert s.calisma_istegi == 0
    assert s.infak_orani == 0.75
    assert s.tip == StratejiTipi.PARAMETRIK


@pytest.mark.parametrize("parametre", STRATEJI_PARAMETRELERI)
@pytest.mark.parametrize("deger", [-0.01, 1.01, float("nan"), float("inf"), "a"])
def test_parametre_dogrulama(parametre, deger):
    with pytest.raises(ValueError, match=parametre):
        replace(arketip_getir("itidal"), **{parametre: deger})


def test_istatistik_matematigi():
    s = istatistik_ozeti([1, 2, 3])
    assert s["mean"] == 2
    assert s["std"] == 1
    assert s["min"] == 1
    assert s["max"] == 3
    assert s["ci95"] == pytest.approx([2 - 1.96 / math.sqrt(3), 2 + 1.96 / math.sqrt(3)])
    assert istatistik_ozeti([5])["ci95"] == [5, 5]
    assert istatistik_ozeti([5])["std"] == 0
    with pytest.raises(ValueError):
        istatistik_ozeti([])


def test_monte_carlo_deterministik():
    stratejiler = [uret() for uret in ARKETIPLER.values()]
    sonuc = monte_carlo(stratejiler, 3, 10, 1)
    assert sonuc == monte_carlo(stratejiler, 3, 10, 1)
    assert len(sonuc) == 5
    assert set(sonuc[0]["metrikler"]) == {"varolus_skoru", "canlilik", "huzur", "serbest_enerji", "kesb"}


@pytest.mark.parametrize("stratejiler,tekrar,adim", [([], 1, 1), ([arketip_getir("itidal")], 0, 1),
                                                    ([arketip_getir("itidal")], 1, 0)])
def test_monte_carlo_gecersiz(stratejiler, tekrar, adim):
    with pytest.raises(ValueError):
        monte_carlo(stratejiler, tekrar, adim)


def test_tarama_optimum():
    temel = arketip_getir("itidal")
    sonuc = parametre_taramasi(temel, "tevekkul_derecesi", [0, 0.5, 1], 10)
    assert sonuc["optimum"] == 1
    assert temel.tevekkul_derecesi == 0.9
    skorlar = [s["metrikler"]["varolus_skoru"] for s in sonuc["sonuclar"]]
    assert skorlar[-1] == max(skorlar)
    assert sonuc == parametre_taramasi(temel, "tevekkul_derecesi", [0, 0.5, 1], 10)


@pytest.mark.parametrize("parametre,degerler", [("yok", [0]), ("infak_orani", []),
                                                ("infak_orani", [1.1])])
def test_tarama_gecersiz(parametre, degerler):
    with pytest.raises(ValueError):
        parametre_taramasi(arketip_getir("itidal"), parametre, degerler)


@pytest.mark.parametrize("parametre", STRATEJI_PARAMETRELERI)
def test_parametrik_duyarlilik(parametre):
    sonuc = parametre_taramasi(arketip_getir("itidal"), parametre,
                              [i / 10 for i in range(11)], 40)
    skorlar = [s["metrikler"]["varolus_skoru"] for s in sonuc["sonuclar"]]
    assert len(set(skorlar)) > 1
    if parametre == "calisma_istegi":
        assert 0 < sonuc["optimum"] < 1
        assert max(skorlar) > max(skorlar[0], skorlar[-1])
    elif parametre == "tevekkul_derecesi":
        assert skorlar == sorted(skorlar)
    elif parametre in ("esbab_bagliligi", "kaygi_egilimi"):
        assert skorlar == sorted(skorlar, reverse=True)
    else:
        assert max(skorlar[1:]) > skorlar[0]


@pytest.mark.parametrize("tohum,ozet", [
    (1, "5518304502187cf00973d2360b5dfbded2a30e9be364df9116205f219ac35b0e"),
    (42, "cddd1e856c9c77e157de54599e6333cea9ca8477e849760534720317eafff2b3"),
])
def test_preset_gecmisi_degismedi(tohum, ozet):
    motor = KureSimulasyonMotoru(
        askerler=[AskerAgent(k, v()) for k, v in ARKETIPLER.items()],
        baslangic_tarla=2000, tohum=tohum)
    motor.calistir(40)
    assert hashlib.sha256(motor.json_export(True).encode()).hexdigest() == ozet


def test_parametrik_tuketim_infak_ve_curume():
    strateji = FelsefiStrateji.ozel(0.8, 0.9, 0.5, 0.1, 0.4)
    asker = AskerAgent("Özel", strateji)
    ofis = KureIArzOfisi()
    ofis.lojistik.sofra_ekmek = 10
    asker.adim_at(ofis, 1, 1)
    assert asker.durum.tuketilen_ekmek == 1
    assert asker.durum.infak_edilen_ekmek == pytest.approx(3.6)
    assert ofis.lojistik.infak_havuzu == pytest.approx(3.6)
    ofis.lojistik.sofra_ekmek = 0
    asker.adim_at(ofis, 1, 1)
    assert asker.durum.tuketilen_ekmek == 2
    ofis.lojistik.sofra_ekmek = 100
    asker.strateji = FelsefiStrateji.ozel(0, 0, 1, 1, 0)
    asker.adim_at(ofis, 1, 1)
    assert ofis.lojistik.toplam_israf_telef > 0


@pytest.mark.parametrize("w,t,e,k,i", [(0, 0, 0, 0, 0), (1, 1, 1, 1, 1), (1, 0, 1, 1, 0)])
def test_parametrik_sinirlar_ve_determinizm(w, t, e, k, i):
    s = FelsefiStrateji.ozel(w, t, e, k, i)
    motor = KureSimulasyonMotoru(askerler=[AskerAgent("Özel", s)], tohum=1)
    motor.calistir(200)
    for kayit in motor.gecmis:
        for alan in ("canlilik", "huzur_skoru", "kaygi_seviyesi", "atalet_azabi", "mesguliyet_nesesi"):
            assert 0 <= kayit.asker_raporlari[0][alan] <= 100
    assert monte_carlo([s], 2, 40, 1) == monte_carlo([s], 2, 40, 1)
