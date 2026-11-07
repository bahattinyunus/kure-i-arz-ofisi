"""
Asker (İnsan / Edge Agent) Ontolojisi
====================================

"Cenab-ı Hak hayat için lâzım olan levazımatı küre-i arz ofisinde
yaratıp cem'ettikten sonra, o erzakın toplanmasını ve sair ahvalini
insana yaptırır ki, insana bir meşguliyet, bir eğlence olsun ve
atalet, betalet azabından kurtulsun."
- Bediüzzaman Said Nursi, Mesnevi-i Nuriye (S. 224)

Asker; rızkın yaratıcısı değil, rızkın lojistiğini, temizliğini,
öğütülmesini ve pişirilmesini icra eden bir ameledir.
Bu amelelik, ceza değil, 'eğlence' (meşguliyet terapisi) formatında bahşedilmiştir.
"""

from enum import Enum
from dataclasses import dataclass, field
from typing import Dict, Any, Optional
from .archetypes import FelsefiStrateji, StratejiTipi
from .ofis import KureIArzOfisi


class GorevAsamasi(Enum):
    BEKLEMEDE = "beklemede"
    TOHUM_EKME = "tohum_ekme"
    TOPLAMA = "toplama"
    TASIMA = "tasima"
    TEMIZLEME = "temizleme"
    OGUTME = "ogutme"
    PISIRME = "pisirme"
    TUKETIM_VE_SUKUR = "tuketim_ve_sukur"
    INFAK_VE_PAYLASIM = "infak_ve_paylasim"


@dataclass
class AskerDurumu:
    canlilik: float = 80.0              # [0 - 100] Yaşam enerjisi
    atalet_azabi: float = 0.0           # [0 - 100] Hareketsizlikten doğan ontolojik acı
    mesguliyet_nesesi: float = 50.0      # [0 - 100] Çalışmanın verdiği ferahlık ('eğlence')
    kaygi_seviyesi: float = 10.0        # [0 - 100] Gelecek endişesi, rızık korkusu
    huzur_skoru: float = 70.0           # [0 - 100] Tevekkül kaynaklı sekine
    toplam_kesb: float = 0.0            # Yapılan toplam faydalı iş
    tuketilen_ekmek: float = 0.0
    infak_edilen_ekmek: float = 0.0     # Başkalarıyla paylaşılan erzak miktarı


class AskerAgent:
    """
    Küre-i Arz Ofisi Askeri (İnsan Özneli Simülasyon Ajanı).
    """

    def __init__(self, ad: str, strateji: FelsefiStrateji):
        self.ad = ad
        self.strateji = strateji
        self.durum = AskerDurumu()
        self.guncel_asama = GorevAsamasi.BEKLEMEDE
        self.sirtindaki_yuk = 0.0
        self.son_eylem_notu = "Vazifeye hazır bekliyor."

    def adim_at(self, ofis: KureIArzOfisi, degirmen_verimi: float, toprak_kalitesi: float) -> str:
        """
        Simülasyonun bir zaman diliminde askerin eylemini ve psikolojik dönüşümünü işletir.
        """
        # 1. Stratejiye göre eyleme karar ver
        if self.strateji.tip == StratejiTipi.ATALET_CEBRIYE:
            return self._eylem_atalet(ofis)
        elif self.strateji.tip == StratejiTipi.HIRS_MUTEZILE:
            return self._eylem_hirs(ofis, degirmen_verimi, toprak_kalitesi)
        elif self.strateji.tip == StratejiTipi.ISTIFCI_KARUN:
            return self._eylem_istifci(ofis, degirmen_verimi, toprak_kalitesi)
        elif self.strateji.tip == StratejiTipi.INFAK_VE_SUKR:
            return self._eylem_infak(ofis, degirmen_verimi, toprak_kalitesi)
        else:
            return self._eylem_itidal(ofis, degirmen_verimi, toprak_kalitesi)

    def _eylem_atalet(self, ofis: KureIArzOfisi) -> str:
        """
        Atalet davranışı: 'Erzak nasıl olsa ofiste var, hükümet verir' diyerek yatış.
        Sonuç: Atalet azabı tavan yapar, mevt-i müteharrik (hareketli ölüm).
        """
        self.guncel_asama = GorevAsamasi.BEKLEMEDE
        
        # Boş kalmanın ontolojik bedeli
        self.durum.atalet_azabi = min(100.0, self.durum.atalet_azabi + 6.0)
        self.durum.mesguliyet_nesesi = max(0.0, self.durum.mesguliyet_nesesi - 5.0)
        self.durum.canlilik = max(5.0, self.durum.canlilik - 3.5)
        self.durum.kaygi_seviyesi = min(100.0, self.durum.kaygi_seviyesi + 4.0)
        self.durum.huzur_skoru = max(0.0, 100.0 - (self.durum.atalet_azabi + self.durum.kaygi_seviyesi) / 2)

        # Eğer hazır ekmek varsa şükürsüz yer, yoksa infak havuzuna bakar, yoksa aç kalır
        yenilen = ofis.sofradan_tuket(0.5)
        if yenilen <= 0 and ofis.lojistik.infak_havuzu > 0:
            yenilen = ofis.infak_havuzundan_tuket(0.5)
            if yenilen > 0:
                self.durum.canlilik = min(100.0, self.durum.canlilik + 2.0)
                self.son_eylem_notu = "İnfak havuzundan sadaka yedi; hayatta kaldı ama tembellik azabı sürüyor."
                return self.son_eylem_notu

        if yenilen > 0:
            self.durum.canlilik = min(100.0, self.durum.canlilik + 2.0)
            self.son_eylem_notu = "Hazır erzakı yedi ama can sıkıntısından bunaldı (Atalet azabı)."
        else:
            self.son_eylem_notu = "Tembellikten kalkıp pişirmedi, aç ve atıl kaldı (Mevt-i müteharrik)."

        return self.son_eylem_notu

    def _eylem_hirs(self, ofis: KureIArzOfisi, degirmen_verimi: float, toprak_kalitesi: float) -> str:
        """
        Hırs davranışı: Her şeyi kendi yarattığına inanır, dinlenmeden çılgınca çalışır.
        Sonuç: Erzak üretir ama stres ve rızık kaygısından ruhu çöker (Burnout).
        """
        # Hırs askeri sürekli döngüde yüksek hızla çalışır
        self.durum.toplam_kesb += 15.0
        
        # Süreçleri hızlıca geçmeye çalışır
        toplanan = ofis.erzak_topla(20.0)
        ofis.ambara_tasi(toplanan)
        temizlenen = ofis.temizle_ve_ayikla(18.0)
        ogutulen = ofis.degirmende_ogut(degirmen_verimi, 15.0)
        pisen = ofis.firinda_pisir(12.0)
        
        yenilen = ofis.sofradan_tuket(2.0)
        self.durum.tuketilen_ekmek += yenilen

        # Aşırı çalışma ve 'yaratıcı benim' illüzyonunun bedeli
        self.durum.atalet_azabi = max(0.0, self.durum.atalet_azabi - 3.0)
        self.durum.kaygi_seviyesi = min(100.0, self.durum.kaygi_seviyesi + 5.5)  # Rızık korkusu
        self.durum.canlilik = max(10.0, self.durum.canlilik - 4.0 + (yenilen * 2))  # Aşırı yorgunluk
        self.durum.mesguliyet_nesesi = max(10.0, self.durum.mesguliyet_nesesi - 2.0) # İş strese dönüştü
        self.durum.huzur_skoru = max(5.0, 100.0 - self.durum.kaygi_seviyesi * 0.9)

        self.guncel_asama = GorevAsamasi.PISIRME
        self.son_eylem_notu = f"Çılgınca çalıştı ({pisen:.1f} ekmek fırınladı) ama 'yarın aç kalır mıyım' kaygısıyla tükendi."
        return self.son_eylem_notu

    def _eylem_itidal(self, ofis: KureIArzOfisi, degirmen_verimi: float, toprak_kalitesi: float) -> str:
        """
        İtidal ve Sünnetullah davranışı:
        Çalışmayı 'eğlence' ve fıtri bir meşguliyet kabul eder.
        Tevekkül sayesinde rızık kaygısı sıfırdır, işi sırayla pür dikkat ve lezzetle yapar.
        """
        notlar = []
        self.durum.atalet_azabi = max(0.0, self.durum.atalet_azabi - 5.0)
        self.durum.kaygi_seviyesi = max(0.0, self.durum.kaygi_seviyesi - 3.0)
        self.durum.mesguliyet_nesesi = min(100.0, self.durum.mesguliyet_nesesi + 4.0)

        # İhtiyaca ve akışa göre aşama yürüt
        if ofis.lojistik.tarla_rezervi < 50.0:
            self.guncel_asama = GorevAsamasi.TOHUM_EKME
            ofis.tarlaya_tohum_ek(5.0, 70.0 * toprak_kalitesi)
            self.durum.toplam_kesb += 5.0
            notlar.append("Toprağa tohum attı, Hükümet'in bereketine tevekkül etti.")
        elif ofis.lojistik.ambar_ham < 30.0 and ofis.lojistik.tarla_rezervi > 0:
            self.guncel_asama = GorevAsamasi.TOPLAMA
            alinan = ofis.erzak_topla(12.0)
            ofis.ambara_tasi(alinan)
            self.durum.toplam_kesb += 8.0
            notlar.append(f"Tarladan {alinan:.1f} birim erzak taşıdı; bedenine sıhhat geldi.")
        elif ofis.lojistik.degirmen_haznesi < 25.0 and ofis.lojistik.ambar_ham > 0:
            self.guncel_asama = GorevAsamasi.TEMIZLEME
            temiz = ofis.temizle_ve_ayikla(10.0)
            self.durum.toplam_kesb += 6.0
            notlar.append(f"Buğdayı samandan ayıkladı ({temiz:.1f} temiz buğday). Zihni dinlendi.")
        elif ofis.lojistik.un_ambari < 20.0 and ofis.lojistik.degirmen_haznesi > 0:
            self.guncel_asama = GorevAsamasi.OGUTME
            un = ofis.degirmende_ogut(degirmen_verimi, 8.0)
            self.durum.toplam_kesb += 7.0
            notlar.append(f"Değirmeni çalıştırdı, {un:.1f} un elde etti. Öğütme ritmi huzur verdi.")
        elif ofis.lojistik.sofra_ekmek < 15.0 and ofis.lojistik.un_ambari > 0:
            self.guncel_asama = GorevAsamasi.PISIRME
            ekmek = ofis.firinda_pisir(7.0)
            self.durum.toplam_kesb += 8.0
            notlar.append(f"Fırında {ekmek:.1f} taze ekmek pişirdi. Pişirme kokusu neşe kattı.")
        else:
            self.guncel_asama = GorevAsamasi.TUKETIM_VE_SUKUR
            yenilen = ofis.sofradan_tuket(1.5)
            self.durum.tuketilen_ekmek += yenilen
            self.durum.canlilik = min(100.0, self.durum.canlilik + 5.0)
            notlar.append(f"Sofradan helal rızkını yedi, Rezzak'a şükretti. Canlılık tazelendi.")

        # Huzur ve canlılık dengesi
        self.durum.canlilik = min(100.0, max(20.0, self.durum.canlilik + 0.5))
        self.durum.huzur_skoru = min(100.0, 100.0 - self.durum.kaygi_seviyesi - self.durum.atalet_azabi)

        self.son_eylem_notu = " ".join(notlar) if notlar else "Nizam içinde vazifesini icra etti."
        return self.son_eylem_notu

    def _eylem_istifci(self, ofis: KureIArzOfisi, degirmen_verimi: float, toprak_kalitesi: float) -> str:
        """
        İstifçilik ve Tekasür (Karun) davranışı:
        Rızkı sadece biriktirmek için hırsla toplar, asla paylaşmaz.
        Sonuç: Ambarda yığılan mahsul çürür/israf olur, mülkiyet endişesi ve şüphe kaygıyı 100'e vurur.
        """
        self.durum.atalet_azabi = max(0.0, self.durum.atalet_azabi - 2.0)
        toplanan = ofis.erzak_topla(25.0)
        ofis.ambara_tasi(toplanan)
        ofis.temizle_ve_ayikla(20.0)
        ofis.degirmende_ogut(degirmen_verimi, 18.0)
        pisen = ofis.firinda_pisir(15.0)
        self.durum.toplam_kesb += 18.0

        yenilen = ofis.sofradan_tuket(3.0)
        self.durum.tuketilen_ekmek += yenilen

        # Çürüme ve israf kanunu devreye girer
        ziyan = ofis.entropik_bozulma_adimi(curume_orani=0.03)

        # Mülk kaygısı ve hırs bedeli
        self.durum.kaygi_seviyesi = min(100.0, self.durum.kaygi_seviyesi + 6.0)
        self.durum.mesguliyet_nesesi = max(5.0, self.durum.mesguliyet_nesesi - 3.0)
        self.durum.huzur_skoru = max(0.0, 100.0 - self.durum.kaygi_seviyesi - ziyan * 2.0)
        self.durum.canlilik = max(15.0, self.durum.canlilik - 2.0)

        self.guncel_asama = GorevAsamasi.PISIRME
        self.son_eylem_notu = f"Ambara yığdı ({pisen:.1f} ekmek), kimseyle paylaşmadı. {ziyan:.1f} erzak telef oldu; mülk kaygısıyla kıvrandı."
        return self.son_eylem_notu

    def _eylem_infak(self, ofis: KureIArzOfisi, degirmen_verimi: float, toprak_kalitesi: float) -> str:
        """
        İnfak, Şükür ve Fütüvvet (Şakir) davranışı:
        Rızkı emanet bilir. Kendi payını yer, fazlasını infak havuzuna bırakır.
        Hükümet'in bereketi sayesinde huzuru ve canlılığı maksimize olur.
        """
        self.durum.atalet_azabi = 0.0
        self.durum.kaygi_seviyesi = max(0.0, self.durum.kaygi_seviyesi - 5.0)
        self.durum.mesguliyet_nesesi = min(100.0, self.durum.mesguliyet_nesesi + 6.0)

        # Nizamlı üretim
        if ofis.lojistik.tarla_rezervi < 80.0:
            self.guncel_asama = GorevAsamasi.TOHUM_EKME
            ofis.tarlaya_tohum_ek(6.0, 85.0 * toprak_kalitesi)
            self.durum.toplam_kesb += 6.0
        else:
            alinan = ofis.erzak_topla(14.0)
            ofis.ambara_tasi(alinan)
            ofis.temizle_ve_ayikla(12.0)
            ofis.degirmende_ogut(degirmen_verimi, 10.0)
            ekmek = ofis.firinda_pisir(8.0)
            self.durum.toplam_kesb += 10.0

        # Kendi payı ve infak
        yenilen = ofis.sofradan_tuket(1.5)
        self.durum.tuketilen_ekmek += yenilen
        
        # Fazlasını infak et
        infak = ofis.infak_et(2.5)
        self.durum.infak_edilen_ekmek += infak

        # Şükür ve infak bereketi ruhu ferahlatır
        self.durum.canlilik = min(100.0, self.durum.canlilik + 4.0)
        self.durum.huzur_skoru = min(100.0, self.durum.huzur_skoru + 5.0)

        self.guncel_asama = GorevAsamasi.INFAK_VE_PAYLASIM
        self.son_eylem_notu = f"Rızkını kazandı, şükretti ve {infak:.1f} ekmeği infak havuzuna bağışladı. Kalbine inşirah indi."
        return self.son_eylem_notu

    def durum_raporu(self) -> Dict[str, Any]:
        return {
            "ad": self.ad,
            "strateji": self.strateji.ad,
            "asama": self.guncel_asama.value,
            "canlilik": round(self.durum.canlilik, 1),
            "atalet_azabi": round(self.durum.atalet_azabi, 1),
            "mesguliyet_nesesi": round(self.durum.mesguliyet_nesesi, 1),
            "kaygi_seviyesi": round(self.durum.kaygi_seviyesi, 1),
            "huzur_skoru": round(self.durum.huzur_skoru, 1),
            "toplam_kesb": round(self.durum.toplam_kesb, 1),
            "tuketilen_ekmek": round(self.durum.tuketilen_ekmek, 1),
            "infak_edilen": round(self.durum.infak_edilen_ekmek, 1),
            "son_eylem": self.son_eylem_notu,
        }
