"""
Küre-i Arz Ofisi Komut Satırı Arayüzü (CLI)
===========================================

Kullanım:
  python -m kure_i_arz.cli run [--steps 40]
  python -m kure_i_arz.cli scenario {atalet|kargo|uc-yol}
  python -m kure_i_arz.cli web [--port 8080]
  python -m kure_i_arz.cli export [--output cikti.json]
"""

import argparse
import sys
import os
import json
import webbrowser
from http.server import HTTPServer, SimpleHTTPRequestHandler
import threading

from .simulation.engine import KureSimulasyonMotoru
from .scenarios.atalet_vs_say import senaryo_atalet_vs_say
from .scenarios.kargo_ve_kesb import senaryo_kargo_ve_kesb
from .scenarios.uc_yol_mukayesesi import senaryo_uc_yol_mukayesesi
from .scenarios.infak_ve_bereket import senaryo_infak_ve_bereket
from .scenarios.aktif_inference_analizi import senaryo_aktif_inference
from .ontology.asker import AskerAgent
from .ontology.archetypes import FelsefiStrateji
from .simulation.metrics import OntolojikMetrikler


BANNER = r"""
   _  ___   _ ___ ___     ___    _   ___ ___    ___  ___ ___ ___ ___ 
  | |/ / | | | _ \ __|___|_ _|  /_\ | _ \_  )__| _ \/ __|_ _| __|_ _|
  | ' <| |_| |   / _|_____| |  / _ \|   // /___| (_) \__ \| || _| | | 
  |_|\_\___/|_|_\___|   |___|/_/ \_\_|_/___|  |___/|___/___|_| |___|
          Rızık, Esbab ve Sa'y Ontolojisi Simülasyonu
"""


def cmd_run(args):
    print(BANNER)
    adim_sayisi = args.steps
    motor = KureSimulasyonMotoru()
    print(f">> Simülasyon başlatılıyor ({adim_sayisi} adım)...")
    
    for i in range(1, adim_sayisi + 1):
        kayit = motor.tek_adim_ilerlet()
        if i % 10 == 0 or i == 1 or i == adim_sayisi:
            print(f"\n[Adım {kayit.adim:02d} | Mevsim: {kayit.mevsim} | Sıcaklık: {kayit.sicaklik:.1f}°C]")
            print(f"  Tarla Rezervi: {kayit.tarla_rezervi:.1f} | Hazır Ekmek: {kayit.sofra_ekmek:.1f}")
            for a in kayit.asker_raporlari:
                print(f"  * {a['ad']:<20}: Canlılık={a['canlilik']:<4.1f} AtaletAzabı={a['atalet_azabi']:<4.1f} Kaygı={a['kaygi_seviyesi']:<4.1f} Huzur={a['huzur_skoru']:<4.1f}")

    print("\n" + "=" * 70)
    print("SİMÜLASYON TAMAMLANDI - GENEL VAROLUŞSAL BİLANÇO")
    print("=" * 70)
    ozet = motor.ozet_rapor()
    print(f"Hükümet'in Halk Ettiği Enerji : {ozet['hukumet_halk_edilen_enerji']} birim")
    print(f"Askerlerin Toplam Kesbi       : {ozet['askerlerin_toplam_kesbi']} birim")
    print(f"İnsanın Kesb Yüzdesi          : %{ozet['kesb_yuzdesi']}")
    print("-" * 70)


def cmd_scenario(args):
    print(BANNER)
    secim = args.name.lower()
    if secim in ["atalet", "atalet-vs-say"]:
        senaryo_atalet_vs_say()
    elif secim in ["kargo", "kesb", "kesb-vs-halk"]:
        senaryo_kargo_ve_kesb()
    elif secim in ["uc-yol", "arketipler", "karsilastirma"]:
        senaryo_uc_yol_mukayesesi()
    elif secim in ["infak", "bereket", "infak-ve-bereket"]:
        senaryo_infak_ve_bereket()
    elif secim in ["active-inference", "inference", "friston", "serbest-enerji"]:
        senaryo_aktif_inference()
    else:
        print(f"Bilinmeyen senaryo: {secim}")
        print("Geçerli senaryolar: atalet, kargo, uc-yol, infak, active-inference")


def cmd_benchmark(args):
    """5 Temel Arketipin 50 Adımlık Büyük Ontolojik Karşılaştırma Turnuvası."""
    print(BANNER)
    adim_sayisi = args.steps
    print(f">> 5 BÜYÜK FELSEFİ ARKETİP TURNUVASI BAŞLIYOR ({adim_sayisi} Adım)...")
    
    askerler = [
        AskerAgent("1. Zeyd (Atalet)", FelsefiStrateji.atalet_cebriye()),
        AskerAgent("2. Amr (Hırs)", FelsefiStrateji.hirs_mutezile()),
        AskerAgent("3. Salih (İtidal)", FelsefiStrateji.itidal()),
        AskerAgent("4. Karun (İstifçi)", FelsefiStrateji.istifci_karun()),
        AskerAgent("5. Şakir (İnfak)", FelsefiStrateji.infak_ve_sukr()),
    ]
    motor = KureSimulasyonMotoru(askerler=askerler, baslangic_tarla=2000.0)
    motor.calistir(adim_sayisi)

    print("\n" + "=" * 95)
    print(" 5 BÜYÜK FELSEFİ ARKETİP BİTİŞ SKORLARI & VAROLUŞ DERECELERİ")
    print("=" * 95)
    print(f"{'Arketip / İsim':<22} | {'Canlılık':<8} | {'Atalet Azabı':<12} | {'Kaygı':<7} | {'Huzur':<7} | {'Free Energy':<11} | {'Varoluş Skoru':<12}")
    print("-" * 95)
    
    skor_tablosu = []
    for a in motor.askerler:
        fe = motor.aktif_inference_modelleri[a.ad].durum.variational_free_energy
        v_skor = OntolojikMetrikler.varolus_kalite_skoru(a.durum.canlilik, a.durum.huzur_skoru, fe, a.durum.atalet_azabi)
        skor_tablosu.append((a, fe, v_skor))

    # Varoluş skoruna göre sırala
    skor_tablosu.sort(key=lambda x: x[2], reverse=True)

    for sira, (a, fe, v_skor) in enumerate(skor_tablosu, 1):
        print(
            f"{a.ad:<22} | "
            f"{a.durum.canlilik:<8.1f} | "
            f"{a.durum.atalet_azabi:<12.1f} | "
            f"{a.durum.kaygi_seviyesi:<7.1f} | "
            f"{a.durum.huzur_skoru:<7.1f} | "
            f"{fe:<11.2f} | "
            f"{v_skor:<12.1f}"
        )
    print("=" * 95)
    print("Kazanan / En Yuksek Varolussal Denge:")
    print(f"[*] {skor_tablosu[0][0].ad} (Skor: {skor_tablosu[0][2]})")
    print("-" * 95)


def cmd_export(args):
    motor = KureSimulasyonMotoru()
    motor.calistir(args.steps)
    dosya = args.output
    with open(dosya, "w", encoding="utf-8") as f:
        f.write(motor.json_export())
    print(f"Simülasyon verisi başarıyla kaydedildi: {dosya}")


def cmd_web(args):
    print(BANNER)
    port = args.port
    kok_dizin = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "web"))
    
    if not os.path.exists(kok_dizin):
        print(f"Web dizini bulunamadı: {kok_dizin}")
        return

    os.chdir(kok_dizin)
    server_address = ("", port)
    
    class CustomHandler(SimpleHTTPRequestHandler):
        def log_message(self, format, *args):
            pass # Sessiz log

    httpd = HTTPServer(server_address, CustomHandler)
    url = f"http://localhost:{port}"
    print(f">> Küre-i Arz Ofisi Görsel Web Paneli Başlatıldı:")
    print(f">> {url}")
    print(">> Çıkış için Ctrl+C tuşlayın.\n")

    if not args.no_browser:
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nWeb sunucusu durduruldu.")
        httpd.server_close()


def main():
    parser = argparse.ArgumentParser(
        description="Küre-i Arz Ofisi: Rızık, Esbab ve Sa'y Ontolojisi Simülasyonu"
    )
    subparsers = parser.add_subparsers(dest="command", help="Komutlar")

    # run komutu
    p_run = subparsers.add_parser("run", help="Simülasyonu çalıştır")
    p_run.add_argument("--steps", type=int, default=40, help="Adım sayısı (Varsayılan: 40)")

    # scenario komutu
    p_scen = subparsers.add_parser("scenario", help="Belirli bir ontolojik senaryoyu çalıştır")
    p_scen.add_argument(
        "name", choices=["atalet", "kargo", "uc-yol", "infak", "active-inference"], help="Senaryo adı"
    )

    # benchmark komutu
    p_bench = subparsers.add_parser("benchmark", help="5 büyük arketipin karşılaştırmalı turnuvasını yürüt")
    p_bench.add_argument("--steps", type=int, default=50, help="Turnuva adım sayısı (Varsayılan: 50)")

    # export komutu
    p_exp = subparsers.add_parser("export", help="Simülasyon verisini JSON olarak dışa aktar")
    p_exp.add_argument("--steps", type=int, default=40, help="Adım sayısı")
    p_exp.add_argument("--output", type=str, default="kure_sim_data.json", help="Çıktı JSON dosya yolu")

    # web komutu
    p_web = subparsers.add_parser("web", help="Etkileşimli web simülasyonunu yerel tarayıcıda aç")
    p_web.add_argument("--port", type=int, default=8080, help="Web portu (Varsayılan: 8080)")
    p_web.add_argument("--no-browser", action="store_true", help="Tarayıcıyı otomatik açma")

    args = parser.parse_args()

    if args.command == "run":
        cmd_run(args)
    elif args.command == "scenario":
        cmd_scenario(args)
    elif args.command == "benchmark":
        cmd_benchmark(args)
    elif args.command == "export":
        cmd_export(args)
    elif args.command == "web":
        cmd_web(args)
    else:
        cmd_run(argparse.Namespace(steps=40))


if __name__ == "__main__":
    main()
