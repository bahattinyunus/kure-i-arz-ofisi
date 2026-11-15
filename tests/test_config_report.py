import json
from pathlib import Path

import pytest

from kure_i_arz.cli import main
from kure_i_arz.config import deney_yukle
from kure_i_arz.simulation.report import kivilcim


ORNEK = Path(__file__).resolve().parents[1] / "examples" / "deney.json"


def test_ornek_yukle_ve_calistir(capsys):
    assert deney_yukle(ORNEK)["steps"] == 40
    assert main(["run", "--config", str(ORNEK)]) == 0
    assert "Deneyci" in capsys.readouterr().out


def test_cli_onceligi(capsys):
    assert main(["report", "--config", str(ORNEK), "--steps", "2", "--seed", "99",
                 "--archetypes", "hirs", "--baslangic-tarla", "12", "--comertlik", "2"]) == 0
    cikti = capsys.readouterr().out
    for metin in ("Adım: 2", "Tohum: 99", "Başlangıç tarla: 12.0", "Cömertlik: 2.0", "hirs_mutezile"):
        assert metin in cikti
    assert "Deneyci" not in cikti


def test_montecarlo_config(capsys):
    assert main(["montecarlo", "--config", str(ORNEK), "--runs", "2", "--json"]) == 0
    veri = json.loads(capsys.readouterr().out)
    assert len(veri) == 3
    assert {s["ad"] for s in veri} >= {"Salih", "Deneyci"}


@pytest.mark.parametrize("veri", [
    [], {"yok": 1}, {"steps": 0}, {"steps": True}, {"seed": "1"}, {"seed": None},
    {"baslangic_tarla": -1}, {"comertlik": 0}, {"comertlik": "1"},
    {"archetypes": []}, {"archetypes": "itidal"}, {"archetypes": [2]},
    {"archetypes": ["karun", "istifci"]}, {"archetypes": [{"ad": ""}]},
    {"archetypes": [{"tip": 2}]}, {"archetypes": [{"tip": "yok"}]},
    {"archetypes": [{"tip": "itidal", "calisma_istegi": 0.5}]},
    {"archetypes": [{"kaygi_egilimi": True}]}, {"archetypes": [{"infak_orani": 2}]},
    {"archetypes": [{"yok": 2}]}, {"archetypes": [{"ad": "a"}, {"ad": "a"}]},
])
def test_gecersiz_config(veri, tmp_path, capsys):
    yol = tmp_path / "deney.json"
    yol.write_text(json.dumps(veri), encoding="utf-8")
    with pytest.raises(SystemExit) as hata:
        main(["run", "--config", str(yol)])
    assert hata.value.code == 2
    assert "error:" in capsys.readouterr().err


@pytest.mark.parametrize("icerik", ['{"steps":1,"steps":2}', '{"archetypes":[{"ad":"a","ad":"b"}]}', '{', '{"comertlik":NaN}'])
def test_json_hatalari(icerik, tmp_path, capsys):
    yol = tmp_path / "deney.json"
    yol.write_text(icerik, encoding="utf-8")
    with pytest.raises(SystemExit) as hata:
        main(["report", "--config", str(yol)])
    assert hata.value.code == 2


def test_rapor_stdout_ve_dosya(tmp_path, capsys):
    args = ["report", "--steps", "40", "--seed", "7"]
    assert main(args) == 0
    rapor = capsys.readouterr().out
    for metin in ("# Küre-i Arz", "## Parametreler", "Varoluş Sıralaması", "Kesb ve Halk",
                  "Bereket çarpanı", "Gini:", "İsraf:", "Zaman İzleri", "█", "Zeyd"):
        assert metin in rapor
    yol = tmp_path / "rapor.md"
    assert main(args + ["--output", str(yol)]) == 0
    assert yol.read_text(encoding="utf-8") == rapor
    assert capsys.readouterr().out == ""


def test_kivilcim():
    assert kivilcim([]) == ""
    assert kivilcim([0, 100]) == "▁█"
    assert len(kivilcim(list(range(101)))) == 60


def test_eksik_config_ve_yazilamayan_rapor(tmp_path, capsys):
    for args in (["run", "--config", str(tmp_path / "yok.json")],
                 ["report", "--steps", "1", "--output", str(tmp_path)]):
        with pytest.raises(SystemExit) as hata:
            main(args)
        assert hata.value.code == 2
