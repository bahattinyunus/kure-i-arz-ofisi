import csv
import io
import json

import pytest

from kure_i_arz import __version__
from kure_i_arz.cli import SENARYOLAR, SENARYO_TAKMA_ADLARI, main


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
