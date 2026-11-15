# Değişiklik Günlüğü

## [1.2.0]

### Eklenenler
- Beş arketip için kısa ad kaydı (`atalet`, `hirs`, `itidal`, `karun`/`istifci`, `infak`/`sukr`) ve doğrulanan özel stratejiler.
- Yeni parametrik strateji: emek, tevekkül, esbab, kaygı ve infak ile sürekli değişen davranış; atalet, tükenmişlik ve paylaşım dengesi. Mevcut preset davranışları korunur.
- `montecarlo`: tekrarlanabilir çoklu tohum deneyleri, ortalama, örneklem standart sapması, min/maks ve normal yaklaşımla %95 güven aralığı; sıralı tablo ve JSON.
- `sweep`: liste veya `başlangıç:bitiş:adım` ile duyarlılık analizi, ASCII çubuklar ve en iyi parametre değeri.
- `run` ve `montecarlo` için `--archetypes`; `ozel:calisma_istegi=0.6,tevekkul_derecesi=0.9` biçiminde özel stratejiler.
- `run`, `montecarlo` ve `report` için doğrulanan JSON deney yapılandırması (`--config`); açık CLI seçenekleri dosyadaki değerleri geçersiz kılar. Örnek: `examples/deney.json`.
- `report`: parametreler, son durum/sıralama, Kesb/Halk, toplumsal metrikler ve Unicode zaman izleri içeren bağımsız Markdown raporu.
- İstatistik, parametrik duyarlılık, preset regresyonu, yapılandırma, rapor ve CLI testleri.

## [1.1.0]

### Eklenenler
- İki yeni arketip: **İstifçi (Karun)** ve **İnfak & Şükür (Şakir)**; infak havuzu, israf/telef (entropik bozulma) mekanizması.
- Yeni senaryolar: `infak` (İnfak ve Bereket) ve `active-inference` (Karl Friston serbest enerji analizi).
- `benchmark` komutu: 5 arketipin varoluş skoruna göre sıralandığı turnuva.
- Toplumsal metrikler: bereket çarpanı, Gini eşitsizlik katsayısı, varoluş kalite skoru, israf oranı.
- `--seed` ile tohumlu, tekrarlanabilir stokastik hava modeli (rüzgar, sıcaklık, nem). Tohum verilmezse simülasyon deterministik kalır.
- `export --format csv`: her adım ve her asker için bir satırlık düz telemetri; `export --history` ile JSON'a adım adım geçmiş eklenir; `--output -` ile standart çıktıya yazılır.
- `scenario --steps` ve senaryo takma adları (`friston`, `bereket`, `kesb`, ...); `kure-sim --version`.
- GitHub Actions CI (Linux + Windows, Python 3.9–3.13).
- Invariant, dışa aktarım ve CLI testleri (16 → 58 test).

### Düzeltilenler
- `atalet_vs_say` senaryosundaki f-string, Python 3.12 öncesinde `SyntaxError` veriyordu; paket 3.9–3.11'de hiç import edilemiyordu.
- Atalet ehlinin serbest enerjisi (F) sınırsız büyüyordu (200 adımda ~777). F artık `MAKS_SERBEST_ENERJI = 25` ile doyuyor.
- Tohum ekiminden doğan mahsul Hükümet'in Halk bilançosuna işlenmiyordu; artık Kesb/Halk oranına dahil.
- Aynı adlı askerler aynı Active Inference modelini paylaşıyordu; artık `ValueError` veriliyor. Negatif tarla, sıfır cömertlik ve negatif adım sayısı da reddediliyor.
- `web` komutu çalışma dizinini (`os.chdir`) değiştirmiyor; port doluysa anlaşılır bir hata veriyor.
- CLI, Windows konsolunda Türkçe karakterler için UTF-8 çıktı kullanıyor; geçersiz `--steps`/`--port` değerleri reddediliyor.
