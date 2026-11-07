"""
Küre-i Arz Ofisi (Earth Office & Logistics Hub) Ontolojisi
=========================================================

"Cenab-ı Hak hayat için lâzım olan levazımatı küre-i arz ofisinde yaratıp cem'ettikten sonra..."
- Bediüzzaman Said Nursi

Küre-i Arz Ofisi; gezegen ölçeğinde çalışan muazzam bir erzak ambarı,
lojistik aktarma istasyonu ve biyokimyasal işleme tesisidir.

İçerisinde ham maddeler (ham buğday), temizleme elekleri, öğütme taşları
(değirmenler) ve pişirme ocakları (fırınlar) barındırır.
"""

from enum import Enum
from dataclasses import dataclass
from typing import Dict, Any


class ErzakTuru(Enum):
    HAM_TOHUM = "ham_tohum"              # Toprağa ekilecek tohum
    BASAK = "tarla_basak"                # Tarlada yetişmiş hasat edilmemiş başak
    HAM_BUGDAY = "ham_bugday"            # Tarladan toplanmış, samanlı dane
    TEMIZ_BUGDAY = "temiz_bugday"        # Samanı ve çöpü ayıklanmış temiz buğday
    UN = "ogutulmus_un"                  # Değirmende öğütülmüş un
    EKMEK = "pismis_ekmek"               # Fırında pişmiş, sofraya hazır nihai rızık


@dataclass
class ErzakPartisi:
    """Belirli bir erzak miktarını ve saflık derecesini temsil eder."""
    tur: ErzakTuru
    miktar: float
    kalite: float = 1.0


@dataclass
class LojistikDurumu:
    tarla_rezervi: float = 500.0         # Tarlada toplanmayı bekleyen potansiyel rızık
    ambar_ham: float = 0.0               # Ofis ambarındaki ham ürün
    temizleme_hatti: float = 0.0         # Ayıklanan miktar
    degirmen_haznesi: float = 0.0        # Değirmende öğütülmeyi bekleyen dane
    un_ambari: float = 0.0               # Hazır un
    firin_haznesi: float = 0.0           # Fırında pişen hamur
    sofra_ekmek: float = 0.0             # Hazır ekmek stoku
    toplam_tuketilen: float = 0.0        # Askere hayat ve neşe veren tüketim
    infak_havuzu: float = 0.0            # Sosyal dayanışma ve infak sandığı
    toplam_israf_telef: float = 0.0      # İsraf, bayatlama ve istifçilikten çürüyen miktar


class KureIArzOfisi:
    """
    Küre-i Arz Ofisi: Dünya yüzündeki lojistik ve işleme merkezi.
    Askerlerin sa'y ve meşguliyet gösterdiği çalışma alanı.
    """

    def __init__(self, baslangic_rezervi: float = 1000.0):
        self.lojistik = LojistikDurumu(tarla_rezervi=baslangic_rezervi)
        self.toplam_islenen_enerji = 0.0
        self.toplam_halk_edilen_mahsul = 0.0

    def tarlaya_tohum_ek(self, tohum_miktari: float, hasat_verimi: float) -> float:
        """Toprağa tohum atılır (kesb); Hükümet'in yarattığı başak tarlaya eklenir."""
        yeni_mahsul = max(0.0, tohum_miktari * hasat_verimi)
        self.lojistik.tarla_rezervi += yeni_mahsul
        self.toplam_halk_edilen_mahsul += yeni_mahsul
        return yeni_mahsul

    def erzak_topla(self, kapasite: float) -> float:
        """1. Aşama: Tarladan toplanıp askerin sırtına/sepetine alınır."""
        alinan = min(self.lojistik.tarla_rezervi, kapasite)
        self.lojistik.tarla_rezervi -= alinan
        return alinan

    def ambara_tasi(self, tasinan: float) -> None:
        """2. Aşama: Tarladan Ofis ambarına nakledilir (Taşıma emeği)."""
        self.lojistik.ambar_ham += tasinan

    def temizle_ve_ayikla(self, islem_kapasitesi: float) -> float:
        """3. Aşama: Saman ve çöpler ayrılır, temiz buğday elde edilir."""
        temizlenecek = min(self.lojistik.ambar_ham, islem_kapasitesi)
        self.lojistik.ambar_ham -= temizlenecek
        
        # %85 saf buğday, %15 saman/çöp (doğal elek)
        temiz_miktar = temizlenecek * 0.85
        self.lojistik.degirmen_haznesi += temiz_miktar
        return temiz_miktar

    def degirmende_ogut(self, degirmen_verimi: float, kapasite: float) -> float:
        """4. Aşama: Değirmen taşları döner, buğday una dönüşür."""
        ogutulecek = min(self.lojistik.degirmen_haznesi, kapasite * degirmen_verimi)
        self.lojistik.degirmen_haznesi -= ogutulecek
        
        self.lojistik.un_ambari += ogutulecek
        return ogutulecek

    def firinda_pisir(self, firin_kapasitesi: float) -> float:
        """5. Aşama: Un su ile yoğrulur, fırında ateşte pişirilir (Ekmek)."""
        hamur = min(self.lojistik.un_ambari, firin_kapasitesi)
        self.lojistik.un_ambari -= hamur
        
        # Su ve mayayla hacim kazanır: 1 kg undan ~1.3 kg ekmek çıkar
        pisen_ekmek = hamur * 1.3
        self.lojistik.sofra_ekmek += pisen_ekmek
        return pisen_ekmek

    def sofradan_tuket(self, miktar: float) -> float:
        """6. Aşama: Asker ekmeği yer, şükreder ve yaşamsal enerjisini yeniler."""
        yenilen = min(self.lojistik.sofra_ekmek, miktar)
        self.lojistik.sofra_ekmek -= yenilen
        self.lojistik.toplam_tuketilen += yenilen
        return yenilen

    def infak_et(self, miktar: float) -> float:
        """Askerin kendi hakkından kısıp infak havuzuna aktardığı rızık payı."""
        verilen = min(self.lojistik.sofra_ekmek, miktar)
        self.lojistik.sofra_ekmek -= verilen
        self.lojistik.infak_havuzu += verilen
        return verilen

    def infak_havuzundan_tuket(self, talep_miktari: float) -> float:
        """Aç, düşkün veya atalet krizindeki askerin sosyal yardımlaşma havuzundan beslenmesi."""
        alinan = min(self.lojistik.infak_havuzu, talep_miktari)
        self.lojistik.infak_havuzu -= alinan
        self.lojistik.toplam_tuketilen += alinan
        return alinan

    def entropik_bozulma_adimi(self, curume_orani: float = 0.01) -> float:
        """
        İsraf ve Telef Kanunu:
        Eğer erzak aşırı istiflenir ve dolaşıma sokulmazsa (tekasür ve istifçilik),
        bayatlar, küflenir veya ziyan olur. İnfak ve dolaşım nimeti taze tutar.
        """
        ziyan = 0.0
        # Sofra ekmeği 50 birimin üzerindeyse ve tüketilmiyorsa hızla bayatlar
        if self.lojistik.sofra_ekmek > 50.0:
            fazlalik = self.lojistik.sofra_ekmek - 50.0
            bayatlayan = fazlalik * (curume_orani * 3.0)
            self.lojistik.sofra_ekmek -= bayatlayan
            ziyan += bayatlayan

        # Ambarda aşırı bekleyen buğday böceklenme/çürüme payı
        if self.lojistik.ambar_ham > 200.0:
            fazla_ham = self.lojistik.ambar_ham - 200.0
            curuyen = fazla_ham * curume_orani
            self.lojistik.ambar_ham -= curuyen
            ziyan += curuyen

        self.lojistik.toplam_israf_telef += ziyan
        return ziyan

    def toplam_stok(self) -> float:
        """Ofisteki tüm aşamalardaki toplam dönüştürülmüş gıda potansiyeli."""
        return (
            self.lojistik.tarla_rezervi +
            self.lojistik.ambar_ham +
            self.lojistik.degirmen_haznesi +
            self.lojistik.un_ambari +
            self.lojistik.sofra_ekmek +
            self.lojistik.infak_havuzu
        )

    def durum_raporu(self) -> Dict[str, Any]:
        return {
            "tarla_rezervi": round(self.lojistik.tarla_rezervi, 1),
            "ambar_ham": round(self.lojistik.ambar_ham, 1),
            "degirmen_haznesi": round(self.lojistik.degirmen_haznesi, 1),
            "un_ambari": round(self.lojistik.un_ambari, 1),
            "sofra_ekmek": round(self.lojistik.sofra_ekmek, 1),
            "infak_havuzu": round(self.lojistik.infak_havuzu, 1),
            "toplam_israf_telef": round(self.lojistik.toplam_israf_telef, 1),
            "toplam_tuketilen": round(self.lojistik.toplam_tuketilen, 1),
        }
