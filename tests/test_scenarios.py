import pytest
from kure_i_arz.scenarios import (
    senaryo_atalet_vs_say,
    senaryo_kargo_ve_kesb,
    senaryo_uc_yol_mukayesesi,
)


def test_senaryo_atalet_vs_say():
    # Hata fırlatmadan tamamlanmalı
    senaryo_atalet_vs_say(adim_sayisi=10)


def test_senaryo_kargo_ve_kesb():
    senaryo_kargo_ve_kesb()


def test_senaryo_uc_yol_mukayesesi():
    senaryo_uc_yol_mukayesesi(adim_sayisi=10)
