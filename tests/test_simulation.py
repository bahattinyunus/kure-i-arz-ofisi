import pytest
from kure_i_arz.simulation import KureSimulasyonMotoru, OntolojikMetrikler, AktifInferenceModeli


def test_motor_adim_ilerletme():
    motor = KureSimulasyonMotoru()
    kayit = motor.tek_adim_ilerlet()
    
    assert kayit.adim == 1
    assert len(kayit.asker_raporlari) == 3
    assert "kul_kesb_yuzdesi" in kayit.kesb_vs_halk
    assert len(motor.gecmis) == 1


def test_motor_calistir_ve_ozet():
    motor = KureSimulasyonMotoru()
    kayitlar = motor.calistir(15)
    assert len(kayitlar) == 15
    
    ozet = motor.ozet_rapor()
    assert ozet["toplam_adim"] == 15
    assert ozet["hukumet_halk_edilen_enerji"] > 0
    assert ozet["askerlerin_toplam_kesbi"] > 0
    
    json_data = motor.json_export()
    assert "hukumet_halk_edilen_enerji" in json_data


def test_ontolojik_metrikler():
    analiz = OntolojikMetrikler.kesb_vs_halk_analizi(kesb_miktari=10.0, halk_enerjisi=990.0)
    assert analiz["kul_kesb_yuzdesi"] == 1.0
    assert analiz["hakk_halk_yuzdesi"] == 99.0
    
    entropi = OntolojikMetrikler.atalet_entropisi(atalet_azabi=80.0, canlilik=20.0)
    assert entropi > 0
    
    huzur = OntolojikMetrikler.huzur_indeksi(canlilik=90, mesguliyet=90, kaygi=5, tevekkul=0.9)
    assert huzur > 70.0


def test_aktif_inference_modeli():
    ai = AktifInferenceModeli()
    
    # Eylem yapıldığında serbest enerji düşer
    durum_eylem = ai.guncelle(yapilan_kesb=10.0, atalet_seviyesi=0.0, tevekkul=0.8)
    fe_aktif = durum_eylem.variational_free_energy
    
    # Eylemsizlikte serbest enerji yükselir
    ai_tembel = AktifInferenceModeli()
    durum_atalet = ai_tembel.guncelle(yapilan_kesb=0.0, atalet_seviyesi=80.0, tevekkul=0.2)
    fe_tembel = durum_atalet.variational_free_energy
    
    assert fe_tembel > fe_aktif


def test_yeni_sosyal_metrikler():
    # Bereket indeksi
    b_rapor = OntolojikMetrikler.bereket_ve_infak_indeksi(toplam_infak=50.0, toplam_tuketilen=100.0)
    assert b_rapor["bereket_carpani"] > 1.0
    assert b_rapor["toplumsal_sekine"] > 0

    # Gini katsayısı
    esit_gini = OntolojikMetrikler.gini_esitsizlik_katsayisi([10.0, 10.0, 10.0])
    assert esit_gini == 0.0

    kutuplu_gini = OntolojikMetrikler.gini_esitsizlik_katsayisi([0.0, 0.0, 100.0])
    assert kutuplu_gini > 0.5

    # Varoluş kalite skoru
    v_skor = OntolojikMetrikler.varolus_kalite_skoru(canlilik=95.0, huzur=95.0, free_energy=0.5, atalet_azabi=0.0)
    assert v_skor > 85.0

    # Telef ve israf oranı
    telef_orani = OntolojikMetrikler.telef_ve_israf_orani(israf_miktari=15.0, toplam_islenen=85.0)
    assert telef_orani == 15.0
