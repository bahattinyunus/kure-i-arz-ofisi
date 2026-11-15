"""
Küre-i Arz Ofisi Komut Satırı Arayüzü (CLI)
===========================================

Kullanım:
  python -m kure_i_arz.cli run [--steps 40] [--seed 42]
  python -m kure_i_arz.cli scenario {atalet|kargo|uc-yol|infak|active-inference} [--steps N]
  python -m kure_i_arz.cli benchmark [--steps 50] [--seed 42]
  python -m kure_i_arz.cli export [--steps 40] [--format json|csv] [--history] [--output dosya]
  python -m kure_i_arz.cli web [--port 8080] [--no-browser]
"""

import argparse
import functools
import json
from decimal import Decimal, InvalidOperation
import os
import sys
import webbrowser
from http.server import HTTPServer, SimpleHTTPRequestHandler
import threading
from typing import List, Optional

from . import __version__

from .simulation.engine import KureSimulasyonMotoru
from .scenarios.atalet_vs_say import senaryo_atalet_vs_say
from .scenarios.kargo_ve_kesb import senaryo_kargo_ve_kesb
from .scenarios.uc_yol_mukayesesi import senaryo_uc_yol_mukayesesi
from .scenarios.infak_ve_bereket import senaryo_infak_ve_bereket
from .scenarios.aktif_inference_analizi import senaryo_aktif_inference
from .ontology.asker import AskerAgent
from .ontology.archetypes import FelsefiStrateji, ARKETIPLER, STRATEJI_PARAMETRELERI, arketip_getir
from .simulation.analysis import monte_carlo, parametre_taramasi, son_metrikler


BANNER = r"""
   _  ___   _ ___ ___     ___    _   ___ ___    ___  ___ ___ ___ ___ 
  | |/ / | | | _ \ __|___|_ _|  /_\ | _ \_  )__| _ \/ __|_ _| __|_ _|
  | ' <| |_| |   / _|_____| |  / _ \|   // /___| (_) \__ \| || _| | | 
  |_|\_\___/|_|_\___|   |___|/_/ \_\_|_/___|  |___/|___/___|_| |___|
          Rızık, Esbab ve Sa'y Ontolojisi Simülasyonu
"""


SENARYOLAR = {
    "atalet": senaryo_atalet_vs_say,
    "kargo": senaryo_kargo_ve_kesb,
    "uc-yol": senaryo_uc_yol_mukayesesi,
    "infak": senaryo_infak_ve_bereket,
    "active-inference": senaryo_aktif_inference,
}

SENARYO_TAKMA_ADLARI = {
    "atalet-vs-say": "atalet",
    "kesb": "kargo",
    "kesb-vs-halk": "kargo",
    "arketipler": "uc-yol",
    "karsilastirma": "uc-yol",
    "bereket": "infak",
    "infak-ve-bereket": "infak",
    "inference": "active-inference",
    "friston": "active-inference",
    "serbest-enerji": "active-inference",
}


def pozitif_tamsayi(deger: str) -> int:
    try:
        sayi = int(deger)
    except ValueError:
        raise argparse.ArgumentTypeError(f"Tam sayı bekleniyordu: {deger!r}")
    if sayi <= 0:
        raise argparse.ArgumentTypeError(f"Pozitif bir değer olmalı: {sayi}")
    return sayi


def port_numarasi(deger: str) -> int:
    sayi = pozitif_tamsayi(deger)
    if sayi > 65535:
        raise argparse.ArgumentTypeError(f"Geçersiz port: {sayi}")
    return sayi


def cmd_run(args):
    print(BANNER)
    adim_sayisi = args.steps
    askerler = None
    if args.archetypes is not None:
        askerler = [AskerAgent(str(i) + ". " + s.ad, s) for i, s in enumerate(args.archetypes, 1)]
    motor = KureSimulasyonMotoru(askerler=askerler, tohum=args.seed)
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
    secim = SENARYO_TAKMA_ADLARI.get(secim, secim)
    senaryo = SENARYOLAR[secim]
    if args.steps is None:
        senaryo()
    else:
        senaryo(adim_sayisi=args.steps)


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
    motor = KureSimulasyonMotoru(askerler=askerler, baslangic_tarla=2000.0, tohum=args.seed)
    motor.calistir(adim_sayisi)

    print("\n" + "=" * 95)
    print(" 5 BÜYÜK FELSEFİ ARKETİP BİTİŞ SKORLARI & VAROLUŞ DERECELERİ")
    print("=" * 95)
    print(f"{'Arketip / İsim':<22} | {'Canlılık':<8} | {'Atalet Azabı':<12} | {'Kaygı':<7} | {'Huzur':<7} | {'Free Energy':<11} | {'Varoluş Skoru':<12}")
    print("-" * 95)
    
    skor_tablosu = []
    for a in motor.askerler:
        metrikler = son_metrikler(motor, a)
        fe = metrikler["serbest_enerji"]
        v_skor = metrikler["varolus_skoru"]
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
    print("Kazanan / En Yüksek Varoluşsal Denge:")
    print(f"[*] {skor_tablosu[0][0].ad} (Skor: {skor_tablosu[0][2]})")
    print("-" * 95)


def arketip_listesi(deger):
    try:
        sonuc = []
        ozel = None
        for parca in deger.split(","):
            parca = parca.strip()
            if parca.startswith("ozel:"):
                ozel = {}
                sonuc.append(ozel)
                parca = parca[5:]
            elif "=" not in parca:
                sonuc.append(arketip_getir(parca))
                ozel = None
                continue
            if ozel is None or "=" not in parca:
                raise ValueError("Özel strateji için ozel:parametre=değer bekleniyordu.")
            ad, sayi = parca.split("=", 1)
            ad = ad.strip()
            if ad not in STRATEJI_PARAMETRELERI or ad in ozel:
                raise ValueError(f"Geçersiz veya yinelenen parametre: {ad!r}")
            ozel[ad] = float(sayi)
        varsayilan = FelsefiStrateji.itidal()
        return [FelsefiStrateji.ozel(**{
            p: s.get(p, getattr(varsayilan, p)) for p in STRATEJI_PARAMETRELERI
        }) if isinstance(s, dict) else s for s in sonuc]
    except ValueError as hata:
        raise argparse.ArgumentTypeError(str(hata))


def tarama_degerleri(deger):
    try:
        if ":" in deger:
            bas, son, adim = [Decimal(s) for s in deger.split(":")]
            if not all(d.is_finite() for d in (bas, son, adim)):
                raise ValueError
            if adim == 0 or (son - bas) * adim < 0:
                raise ValueError
            adet = int((son - bas) / adim) + 1
            if adet > 10001:
                raise ValueError
            degerler = [float(bas + i * adim) for i in range(adet)]
        else:
            degerler = [float(s) for s in deger.split(",")]
        if not degerler or any(not 0 <= d <= 1 for d in degerler):
            raise ValueError
        return degerler
    except (ValueError, InvalidOperation, OverflowError):
        raise argparse.ArgumentTypeError(
            "Değerler [0, 1] aralığında virgüllü liste veya başlangıç:bitiş:adım olmalıdır.")


def tek_arketip(deger):
    try:
        return arketip_getir(deger)
    except ValueError as hata:
        raise argparse.ArgumentTypeError(str(hata))


def cmd_montecarlo(args):
    stratejiler = args.archetypes or [uret() for uret in ARKETIPLER.values()]
    sonuc = monte_carlo(stratejiler, args.runs, args.steps, args.seed)
    sonuc.sort(key=lambda s: s["metrikler"]["varolus_skoru"]["mean"], reverse=True)
    if args.json:
        print(json.dumps(sonuc, ensure_ascii=False, indent=2))
        return
    print(f"{'Arketip':<26} | Ortalama | Std     | Min     | Max     | %95 Güven Aralığı")
    for satir in sonuc:
        s = satir["metrikler"]["varolus_skoru"]
        print(f"{satir['arketip']:<26} | {s['mean']:8.2f} | {s['std']:7.2f} | "
              f"{s['min']:7.2f} | {s['max']:7.2f} | [{s['ci95'][0]:.2f}, {s['ci95'][1]:.2f}]")


def cmd_sweep(args):
    sonuc = parametre_taramasi(args.base, args.param, args.values, args.steps, args.seed)
    if args.json:
        print(json.dumps(sonuc, ensure_ascii=False, indent=2))
        return
    print(f"{args.param:<22} | Varoluş Skoru | Duyarlılık")
    for satir in sonuc["sonuclar"]:
        skor = satir["metrikler"]["varolus_skoru"]
        cubuk = "#" * int(skor / 2.5)
        isaret = " * optimum" if satir["deger"] == sonuc["optimum"] else ""
        print(f"{satir['deger']:<22g} | {skor:13.2f} | {cubuk}{isaret}")


def cmd_export(args):
    motor = KureSimulasyonMotoru(tohum=args.seed)
    motor.calistir(args.steps)
    if args.format == "csv":
        icerik = motor.csv_export()
    else:
        icerik = motor.json_export(gecmis_dahil=args.history)

    dosya = args.output or f"kure_sim_data.{args.format}"
    if dosya == "-":
        sys.stdout.write(icerik)
        return
    with open(dosya, "w", encoding="utf-8", newline="") as f:
        f.write(icerik)
    print(f"Simülasyon verisi başarıyla kaydedildi: {dosya}")


def cmd_web(args):
    print(BANNER)
    port = args.port
    kok_dizin = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "web"))
    
    if not os.path.exists(kok_dizin):
        print(f"Web dizini bulunamadı: {kok_dizin}")
        return 1

    class SessizHandler(SimpleHTTPRequestHandler):
        def log_message(self, format, *args):
            pass

    handler = functools.partial(SessizHandler, directory=kok_dizin)
    try:
        httpd = HTTPServer(("", port), handler)
    except OSError as hata:
        print(f"Web sunucusu {port} portunda başlatılamadı: {hata}")
        return 1
    url = f"http://localhost:{port}"
    print(">> Küre-i Arz Ofisi Görsel Web Paneli Başlatıldı:")
    print(f">> {url}")
    print(">> Çıkış için Ctrl+C tuşlayın.\n")

    if not args.no_browser:
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nWeb sunucusu durduruldu.")
        httpd.server_close()


def parser_olustur() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="kure-sim",
        description="Küre-i Arz Ofisi: Rızık, Esbab ve Sa'y Ontolojisi Simülasyonu",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    subparsers = parser.add_subparsers(dest="command", help="Komutlar")

    def seed_ekle(alt_parser):
        alt_parser.add_argument(
            "--seed", type=int, default=None,
            help="Stokastik hava modeli için tohum (verilmezse deterministik çalışır)",
        )

    p_run = subparsers.add_parser("run", help="Simülasyonu çalıştır")
    p_run.add_argument("--steps", type=pozitif_tamsayi, default=40, help="Adım sayısı (Varsayılan: 40)")
    seed_ekle(p_run)

    p_scen = subparsers.add_parser("scenario", help="Belirli bir ontolojik senaryoyu çalıştır")
    p_scen.add_argument(
        "name",
        type=str.lower,
        choices=list(SENARYOLAR) + list(SENARYO_TAKMA_ADLARI),
        metavar="name",
        help="Senaryo adı: " + ", ".join(SENARYOLAR),
    )
    p_scen.add_argument("--steps", type=pozitif_tamsayi, default=None, help="Adım sayısı (senaryo varsayılanı)")

    p_bench = subparsers.add_parser("benchmark", help="5 büyük arketipin karşılaştırmalı turnuvasını yürüt")
    p_bench.add_argument("--steps", type=pozitif_tamsayi, default=50, help="Turnuva adım sayısı (Varsayılan: 50)")
    seed_ekle(p_bench)

    p_run.add_argument("--archetypes", type=arketip_listesi, default=None, help="Virgülle ayrılmış arketip adları")
    p_mc = subparsers.add_parser("montecarlo", help="Çoklu tohum istatistik analizi")
    p_mc.add_argument("--runs", type=pozitif_tamsayi, default=100)
    p_mc.add_argument("--archetypes", type=arketip_listesi, default=None)
    p_sw = subparsers.add_parser("sweep", help="Tek parametre duyarlılık analizi")
    p_sw.add_argument("--param", choices=STRATEJI_PARAMETRELERI, required=True)
    p_sw.add_argument("--values", type=tarama_degerleri, required=True)
    p_sw.add_argument("--base", type=tek_arketip, default="itidal")
    for p_analiz in (p_mc, p_sw):
        p_analiz.add_argument("--steps", type=pozitif_tamsayi, default=40)
        p_analiz.add_argument("--seed", type=int, default=42)
        p_analiz.add_argument("--json", action="store_true")

    p_exp = subparsers.add_parser("export", help="Simülasyon verisini JSON veya CSV olarak dışa aktar")
    p_exp.add_argument("--steps", type=pozitif_tamsayi, default=40, help="Adım sayısı")
    p_exp.add_argument("--format", choices=["json", "csv"], default="json", help="Çıktı biçimi (Varsayılan: json)")
    p_exp.add_argument("--history", action="store_true", help="JSON çıktısına adım adım geçmişi ekle")
    p_exp.add_argument(
        "--output", type=str, default=None,
        help="Çıktı dosya yolu ('-' = standart çıktı, varsayılan: kure_sim_data.<format>)",
    )
    seed_ekle(p_exp)

    p_web = subparsers.add_parser("web", help="Etkileşimli web simülasyonunu yerel tarayıcıda aç")
    p_web.add_argument("--port", type=port_numarasi, default=8080, help="Web portu (Varsayılan: 8080)")
    p_web.add_argument("--no-browser", action="store_true", help="Tarayıcıyı otomatik açma")

    return parser


KOMUTLAR = {
    "montecarlo": cmd_montecarlo,
    "sweep": cmd_sweep,
    "run": cmd_run,
    "scenario": cmd_scenario,
    "benchmark": cmd_benchmark,
    "export": cmd_export,
    "web": cmd_web,
}


def main(argv: Optional[List[str]] = None) -> int:
    for akis in (sys.stdout, sys.stderr):
        if hasattr(akis, "reconfigure"):
            try:
                akis.reconfigure(encoding="utf-8")
            except (ValueError, OSError):
                pass

    args = parser_olustur().parse_args(argv)
    if args.command is None:
        args = argparse.Namespace(command="run", steps=40, seed=None, archetypes=None)
    sonuc = KOMUTLAR[args.command](args)
    return sonuc if isinstance(sonuc, int) else 0


if __name__ == "__main__":
    sys.exit(main())
