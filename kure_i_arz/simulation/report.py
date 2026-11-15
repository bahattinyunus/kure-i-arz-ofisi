"""Bağımsız Markdown deney raporu."""

from .analysis import son_metrikler


def kivilcim(degerler):
    """[0, 100] sabit ölçeğinde en çok 60 karakterlik zaman izi."""
    if not degerler:
        return ""
    indisler = [round(i * (len(degerler) - 1) / 59) for i in range(60)] if len(degerler) > 60 else range(len(degerler))
    return "".join("▁▂▃▄▅▆▇█"[min(7, max(0, int(degerler[i] * 7 / 100)))] for i in indisler)


def _metin(deger):
    return str(deger).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "&#124;").replace("\n", " ").replace("\r", " ")


def markdown_rapor(motor, baslangic_tarla, comertlik):
    """Tamamlanmış motorun parametrelerini, sıralamasını ve zaman izlerini verir."""
    satirlar = ["# Küre-i Arz Deney Raporu", "", "## Parametreler", "",
                f"- Adım: {motor.adim}", f"- Tohum: {motor.tohum}",
                f"- Başlangıç tarla: {baslangic_tarla}", f"- Cömertlik: {comertlik}"]
    for a in motor.askerler:
        s = a.strateji
        satirlar.append(f"- {_metin(a.ad)} ({s.tip.value}): çalışma={s.calisma_istegi}, "
                        f"tevekkül={s.tevekkul_derecesi}, esbab={s.esbab_bagliligi}, "
                        f"kaygı={s.kaygi_egilimi}, infak={s.infak_orani}")
    satirlar += ["", "## Son Durum ve Varoluş Sıralaması", "",
                 "| Sıra | Ajan | Canlılık | Huzur | Serbest enerji | Kesb | Varoluş skoru |",
                 "| --- | --- | --- | --- | --- | --- | --- |"]
    skorlar = [(a, son_metrikler(motor, a)) for a in motor.askerler]
    for i, (a, m) in enumerate(sorted(skorlar, key=lambda s: s[1]["varolus_skoru"], reverse=True), 1):
        satirlar.append(f"| {i} | {_metin(a.ad)} | {m['canlilik']:.2f} | {m['huzur']:.2f} | "
                        f"{m['serbest_enerji']:.3f} | {m['kesb']:.2f} | {m['varolus_skoru']:.2f} |")
    ozet = motor.ozet_rapor()
    sosyal = motor.gecmis[-1].toplumsal_metrikler
    satirlar += ["", "## Kesb ve Halk", "",
                 f"- Kesb: {ozet['askerlerin_toplam_kesbi']}",
                 f"- Halk enerjisi: {ozet['hukumet_halk_edilen_enerji']}",
                 f"- Kesb yüzdesi: %{ozet['kesb_yuzdesi']}", "", "## Toplumsal Metrikler", "",
                 f"- Bereket çarpanı: {sosyal['bereket']['bereket_carpani']}",
                 f"- Gini: {sosyal['gini_esitsizlik']}",
                 f"- İnfak: {sosyal['toplam_infak']}", f"- İsraf: {sosyal['toplam_israf']}",
                 "", "## Zaman İzleri", "", "Sabit ölçek: ▁ = 0, █ = 100; zaman soldan sağa.", "",
                 "| Ajan | Canlılık | Huzur |", "| --- | --- | --- |"]
    for i, a in enumerate(motor.askerler):
        raporlar = [k.asker_raporlari[i] for k in motor.gecmis]
        can = kivilcim([r["canlilik"] for r in raporlar])
        huzur = kivilcim([r["huzur_skoru"] for r in raporlar])
        satirlar.append(f"| {_metin(a.ad)} | {can} | {huzur} |")
    return "\n".join(satirlar) + "\n"
