import pytest
from kure_i_arz.ontology import (
    Hukumet,
    EsbabPerdesi,
    KureIArzOfisi,
    AskerAgent,
    FelsefiStrateji,
    StratejiTipi,
    GorevAsamasi,
)


def test_hukumet_enerji_ve_garanti():
    hukumet = Hukumet(cömertlik_katsayisi=1.2)
    tahsisat = hukumet.riziki_garanti_et(asker_sayisi=3)
    assert tahsisat == 3 * 100.0 * 1.2
    
    # Halk etme testi
    hasat = hukumet.halk_et(tohum_sayisi=10, toprak_kalitesi=1.0)
    assert hasat > 0
    assert hukumet.toplam_halk_edilen_enerji > 0


def test_esbab_mevsim_gecisleri():
    esbab = EsbabPerdesi()
    dongu = esbab.adim_ilerle(0.1)
    assert "İlkbahar" in dongu.mevsim_adi
    
    dongu_yaz = esbab.adim_ilerle(0.35)
    assert "Yaz" in dongu_yaz.mevsim_adi
    assert esbab.degirmen_verimi() > 0


def test_kure_ofisi_lojistik_hattı():
    ofis = KureIArzOfisi(baslangic_rezervi=100.0)
    
    # 1. Topla
    toplanan = ofis.erzak_topla(20.0)
    assert toplanan == 20.0
    assert ofis.lojistik.tarla_rezervi == 80.0
    
    # 2. Taşı
    ofis.ambara_tasi(toplanan)
    assert ofis.lojistik.ambar_ham == 20.0
    
    # 3. Temizle
    temiz = ofis.temizle_ve_ayikla(20.0)
    assert temiz == 20.0 * 0.85
    assert ofis.lojistik.degirmen_haznesi == 17.0
    
    # 4. Öğüt
    un = ofis.degirmende_ogut(degirmen_verimi=1.0, kapasite=17.0)
    assert un == 17.0
    assert ofis.lojistik.un_ambari == 17.0
    
    # 5. Pişir
    ekmek = ofis.firinda_pisir(10.0)
    assert ekmek == 10.0 * 1.3
    assert ofis.lojistik.sofra_ekmek == 13.0
    
    # 6. Tüket
    yenilen = ofis.sofradan_tuket(5.0)
    assert yenilen == 5.0
    assert ofis.lojistik.sofra_ekmek == 8.0
    assert ofis.lojistik.toplam_tuketilen == 5.0


def test_asker_arketipleri():
    s_atalet = FelsefiStrateji.atalet_cebriye()
    s_hirs = FelsefiStrateji.hirs_mutezile()
    s_itidal = FelsefiStrateji.itidal()

    assert s_atalet.tip == StratejiTipi.ATALET_CEBRIYE
    assert s_hirs.tip == StratejiTipi.HIRS_MUTEZILE
    assert s_itidal.tip == StratejiTipi.ITIDAL_SAY_VE_TEVEKKUL
    
    asker = AskerAgent("Test Ali", s_itidal)
    assert asker.durum.canlilik == 80.0


def test_infak_ve_istifci_arketipleri():
    s_karun = FelsefiStrateji.istifci_karun()
    s_sakir = FelsefiStrateji.infak_ve_sukr()

    assert s_karun.tip == StratejiTipi.ISTIFCI_KARUN
    assert s_sakir.tip == StratejiTipi.INFAK_VE_SUKR
    assert s_sakir.infak_orani > 0.3
    assert s_karun.infak_orani == 0.0

    ofis = KureIArzOfisi(baslangic_rezervi=300.0)
    asker_sakir = AskerAgent("Şakir", s_sakir)
    notu = asker_sakir.adim_at(ofis, degirmen_verimi=1.0, toprak_kalitesi=1.0)
    assert asker_sakir.durum.huzur_skoru > 0
    assert asker_sakir.durum.atalet_azabi == 0.0


def test_ofis_infak_ve_israf_mekanizmasi():
    ofis = KureIArzOfisi(baslangic_rezervi=100.0)
    ofis.lojistik.sofra_ekmek = 30.0
    
    # İnfak et
    infak = ofis.infak_et(10.0)
    assert infak == 10.0
    assert ofis.lojistik.sofra_ekmek == 20.0
    assert ofis.lojistik.infak_havuzu == 10.0

    # Havuzdan tüket
    alinan = ofis.infak_havuzundan_tuket(4.0)
    assert alinan == 4.0
    assert ofis.lojistik.infak_havuzu == 6.0

    # Aşırı istifçilikte entropik bozulma
    ofis.lojistik.sofra_ekmek = 80.0
    ziyan = ofis.entropik_bozulma_adimi(curume_orani=0.05)
    assert ziyan > 0
    assert ofis.lojistik.toplam_israf_telef > 0
