import pytest
from kure_i_arz.scenarios import (
    senaryo_atalet_vs_say,
    senaryo_kargo_ve_kesb,
    senaryo_uc_yol_mukayesesi,
    senaryo_infak_ve_bereket,
    senaryo_aktif_inference,
)


def test_senaryo_atalet_vs_say():
    # Hata fırlatmadan tamamlanmalı
    senaryo_atalet_vs_say(adim_sayisi=10)


def test_senaryo_kargo_ve_kesb():
    senaryo_kargo_ve_kesb()


def test_senaryo_uc_yol_mukayesesi():
    senaryo_uc_yol_mukayesesi(adim_sayisi=10)


def test_senaryo_infak_ve_bereket():
    senaryo_infak_ve_bereket(adim_sayisi=10)


def test_senaryo_aktif_inference():
    senaryo_aktif_inference(adim_sayisi=10)
