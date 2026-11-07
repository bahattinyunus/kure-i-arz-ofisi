import csv
import io
import json

import pytest

from kure_i_arz.ontology import AskerAgent, EsbabPerdesi, FelsefiStrateji
from kure_i_arz.simulation import KureSimulasyonMotoru


def test_ayni_tohum_ayni_sonucu_verir():
    a = KureSimulasyonMotoru(tohum=11)
    b = KureSimulasyonMotoru(tohum=11)
    a.calistir(60)
    b.calistir(60)
    assert a.json_export(gecmis_dahil=True) == b.json_export(gecmis_dahil=True)


def test_farkli_tohum_hava_sartlarini_degistirir():
    a = KureSimulasyonMotoru(tohum=1)
    b = KureSimulasyonMotoru(tohum=2)
    a.calistir(20)
    b.calistir(20)
    assert [k.sicaklik for k in a.gecmis] != [k.sicaklik for k in b.gecmis]


def test_tohumsuz_esbab_deterministiktir():
    esbab = EsbabPerdesi()
    esbab.adim_ilerle(0.3)
    assert esbab.dongu.ruzgar_hizi == EsbabPerdesi.TABAN_RUZGAR_HIZI
    assert esbab.degirmen_verimi() == pytest.approx(1.2)


def test_tohumlu_esbab_degirmen_verimi_sinirlarda():
    esbab = EsbabPerdesi(tohum=5)
    for i in range(200):
        esbab.adim_ilerle((i % 40) / 40.0)
        assert 0.5 <= esbab.degirmen_verimi() <= 1.5
        assert 0.0 <= esbab.dongu.ruzgar_hizi <= 30.0


def test_json_export_gecmis_dahil():
    motor = KureSimulasyonMotoru(tohum=0)
    motor.calistir(7)
    ozet = json.loads(motor.json_export())
    assert "gecmis" not in ozet
    assert ozet["tohum"] == 0

    tam = json.loads(motor.json_export(gecmis_dahil=True))
    assert len(tam["gecmis"]) == 7
    assert tam["gecmis"][-1]["adim"] == 7
    assert {"bereket", "gini_esitsizlik"} <= set(tam["gecmis"][0]["toplumsal_metrikler"])


def test_csv_export_her_adim_ve_asker_icin_satir():
    motor = KureSimulasyonMotoru()
    motor.calistir(5)
    satirlar = list(csv.DictReader(io.StringIO(motor.csv_export())))
    assert len(satirlar) == 5 * len(motor.askerler)
    assert satirlar[0].keys() == set(KureSimulasyonMotoru.CSV_ALANLARI)
    assert satirlar[-1]["adim"] == "5"


def test_gecersiz_parametreler_reddedilir():
    with pytest.raises(ValueError):
        KureSimulasyonMotoru(baslangic_tarla=-1.0)
    with pytest.raises(ValueError):
        KureSimulasyonMotoru(cömertlik=0.0)
    with pytest.raises(ValueError):
        KureSimulasyonMotoru().calistir(-5)


def test_ayni_adli_askerler_reddedilir():
    askerler = [
        AskerAgent("Ali", FelsefiStrateji.itidal()),
        AskerAgent("Ali", FelsefiStrateji.atalet_cebriye()),
    ]
    with pytest.raises(ValueError):
        KureSimulasyonMotoru(askerler=askerler)
