import csv
import io
import json

import pytest

from kure_i_arz import __version__
from kure_i_arz.cli import SENARYOLAR, SENARYO_TAKMA_ADLARI, main, arketip_listesi


def test_version(capsys):
    with pytest.raises(SystemExit) as cikis:
        main(["--version"])
    assert cikis.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_run_komutu(capsys):
    assert main(["run", "--steps", "3", "--seed", "1"]) == 0
    cikti = capsys.readouterr().out
    assert "SİMÜLASYON TAMAMLANDI" in cikti
    assert "Adım 03" in cikti


@pytest.mark.parametrize("ad", list(SENARYOLAR) + list(SENARYO_TAKMA_ADLARI))
def test_tum_senaryolar_ve_takma_adlar(ad, capsys):
    assert main(["scenario", ad, "--steps", "3"]) == 0
    assert "SENARYO" in capsys.readouterr().out


def test_bilinmeyen_senaryo_hata_verir(capsys):
    with pytest.raises(SystemExit) as cikis:
        main(["scenario", "yok-boyle-bir-senaryo"])
    assert cikis.value.code == 2


@pytest.mark.parametrize("arg", ["0", "-3", "abc"])
def test_gecersiz_adim_sayisi(arg, capsys):
    with pytest.raises(SystemExit) as cikis:
        main(["run", "--steps", arg])
    assert cikis.value.code == 2


def test_benchmark(capsys):
    assert main(["benchmark", "--steps", "10"]) == 0
    cikti = capsys.readouterr().out
    assert "Kazanan" in cikti
    assert "Şakir" in cikti


def test_export_json_gecmisli(tmp_path):
    dosya = tmp_path / "veri.json"
    assert main(["export", "--steps", "4", "--history", "--output", str(dosya)]) == 0
    veri = json.loads(dosya.read_text(encoding="utf-8"))
    assert veri["toplam_adim"] == 4
    assert len(veri["gecmis"]) == 4


def test_export_csv_stdout(capsys):
    assert main(["export", "--steps", "2", "--format", "csv", "--output", "-"]) == 0
    satirlar = list(csv.DictReader(io.StringIO(capsys.readouterr().out)))
    assert len(satirlar) == 2 * 3


def test_export_varsayilan_dosya_adi(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert main(["export", "--steps", "1", "--format", "csv"]) == 0
    assert (tmp_path / "kure_sim_data.csv").exists()


def test_montecarlo_json(capsys):
    assert main(["montecarlo", "--runs", "2", "--steps", "3", "--seed", "1",
                 "--archetypes", "atalet,infak", "--json"]) == 0
    veri = json.loads(capsys.readouterr().out)
    assert len(veri) == 2
    assert veri[0]["metrikler"]["varolus_skoru"]["mean"] >= veri[1]["metrikler"]["varolus_skoru"]["mean"]


@pytest.mark.parametrize("degerler", ["0:1:0.25", "0,0.25,0.5,0.75,1"])
def test_sweep_json(degerler, capsys):
    assert main(["sweep", "--param", "calisma_istegi", "--values", degerler,
                 "--steps", "3", "--json"]) == 0
    veri = json.loads(capsys.readouterr().out)
    assert [s["deger"] for s in veri["sonuclar"]] == [0, 0.25, 0.5, 0.75, 1]
    assert veri["optimum"] in [0, 0.25, 0.5, 0.75, 1]


@pytest.mark.parametrize("args", [
    ["montecarlo", "--runs", "0"], ["run", "--archetypes", "yok"],
    ["montecarlo", "--archetypes", ""],
    *[["sweep", "--param", "calisma_istegi", "--values", v]
      for v in ["", "nan", "0:1:0", "1:0:0.1", "0:1", "0,2", "a", "0:1:nan"]],
    ["sweep", "--param", "yok", "--values", "0"],
    ["sweep", "--param", "infak_orani", "--values", "0", "--base", "yok"],
])
def test_analiz_arguman_hatalari(args, capsys):
    with pytest.raises(SystemExit) as cikis:
        main(args)
    assert cikis.value.code == 2
    assert "error:" in capsys.readouterr().err


def test_run_arketip_secimi(capsys):
    assert main(["run", "--steps", "1", "--archetypes", "karun"]) == 0
    cikti = capsys.readouterr().out
    assert "Karun" in cikti
    assert "Zeyd" not in cikti


def test_ozel_arketip_ayristirma():
    from kure_i_arz.ontology.archetypes import FelsefiStrateji
    sonuc = arketip_listesi("itidal,ozel:calisma_istegi=0.6,tevekkul_derecesi=0.9,hirs,ozel:infak_orani=1")
    assert len(sonuc) == 4
    assert sonuc[1] == FelsefiStrateji.ozel(0.6, 0.9, 0.5, 0.1, 0.15)
    assert sonuc[-1].infak_orani == 1


@pytest.mark.parametrize("komut", ["run", "montecarlo"])
def test_ozel_arketip_cli(komut, capsys):
    args = [komut, "--steps", "3", "--archetypes", "itidal,ozel:calisma_istegi=0.3"]
    if komut == "montecarlo":
        args += ["--runs", "2", "--json"]
    assert main(args) == 0
    cikti = capsys.readouterr().out
    if komut == "montecarlo":
        assert {s["arketip"] for s in json.loads(cikti)} == {"parametrik", "itidal_say_ve_tevekkul"}
    else:
        assert "Özel strateji" in cikti


@pytest.mark.parametrize("deger", ["ozel:", "ozel:yok=1", "ozel:infak_orani=nan",
                                    "ozel:infak_orani=2", "ozel:infak_orani=a",
                                    "ozel:infak_orani=0,infak_orani=1", "calisma_istegi=0.3"])
def test_ozel_arketip_hatalari(deger, capsys):
    with pytest.raises(SystemExit) as cikis:
        main(["run", "--archetypes", deger])
    assert cikis.value.code == 2
