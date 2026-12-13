# `kure-i-arz-ofisi`

**Küre-i Arz Ofisi: Rızık, Esbab, İnfak ve Sa'y Ontolojisi Hesaplamalı Simülasyonu**

> *"İnsanın atalet (eylemsizlik) azabından kurtarılıp, sa'y (çalışma) eğlencesiyle kâinat sistemine entegre edilmesinin sibernetik, ontolojik ve bilişsel modellemesi."*

[![Tests](https://github.com/bahattinyunus/kure-i-arz-ofisi/actions/workflows/tests.yml/badge.svg)](https://github.com/bahattinyunus/kure-i-arz-ofisi/actions/workflows/tests.yml)
[![Python Version](https://img.shields.io/badge/python-3.9%20%7C%203.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue.svg)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/License-MIT-amber.svg)](LICENSE)
[![Interface](https://img.shields.io/badge/UI-Interactive%20Web%20Dashboard-indigo.svg)](web/index.html)
[![Ontology](https://img.shields.io/badge/Ontology-Mesnevi--i%20Nuriye%20s.224-orange.svg)](#-temel-teorem-core-theorem)
[![Active Inference](https://img.shields.io/badge/Cognitive-Karl%20Friston%20FEP-purple.svg)](#-bilişsel-sibernetik-aktif-inference-ve-serbest-enerji)

---

## 📑 İçindekiler
1. [📖 Temel Teorem (Core Theorem)](#-temel-teorem-core-theorem)
2. [🏛️ Kâinat İşletim Sistemi ve 4 Katmanlı Mimari](#️-kâinat-işletim-sistemi-ve-4-katmanlı-mimari)
3. [🧬 Kesb-i Kul vs. Halk-ı Hak: Enerji Termodinamiği](#-kesb-i-kul-vs-halk-ı-hak-enerji-termodinamiği)
4. [⚡ Atalet Azabı ve Varoluşsal Entropi (Mevt-i Müteharrik)](#-atalet-azabı-ve-varoluşsal-entropi-mevt-i-müteharrik)
5. [🧠 Bilişsel Sibernetik: Aktif İnference ve Serbest Enerji](#-bilişsel-sibernetik-aktif-inference-ve-serbest-enerji)
6. [🌾 Küre-i Arz Ofisi: 6 Aşamalı Lojistik Döngü](#-küre-i-arz-ofisi-6-aşamalı-lojistik-döngü)
7. [🎭 5 Büyük Felsefi Arketip ve Mukayese Matrisi](#-5-büyük-felsefi-arketip-ve-mukayese-matrisi)
8. [🤝 İnfak, İsraf ve Şükür-Bereket Dinamiği](#-infak-israf-ve-şükür-bereket-dinamiği)
9. [📐 Matematiksel ve Sibernetik Formülasyon Kütüphanesi](#-matematiksel-ve-sibernetik-formülasyon-kütüphanesi)
10. [🧪 5 Bilimsel ve Felsefi Simülasyon Deneyi](#-5-bilimsel-ve-felsefi-simülasyon-deneyi)
11. [💻 Kurulum ve Kapsamlı CLI Kullanım Kılavuzu](#-kurulum-ve-kapsamlı-cli-kullanım-kılavuzu)
12. [🌐 Etkileşimli Görsel Web Paneli (Canvas Engine)](#-etkileşimli-görsel-web-paneli-canvas-engine)
13. [📂 Proje Dizin Yapısı & Modüler Mimari](#-proje-dizin-yapısı--modüler-mimari)
14. [🔬 Testler ve Kalite Kontrol](#-testler-ve-kalite-kontrol)
15. [📚 Felsefi ve Akademik Kaynakça](#-felsefi-ve-akademik-kaynakça)
16. [📜 Lisans](#-lisans)

---

## 📖 Temel Teorem (Core Theorem)

> *"Evet madem hayatı veren odur. O hayatı koruyacak levazımatı da o verecektir. Yalnız, hükûmetin asker için ofislerde cem'ettiği erzakı askerlere taşıttırdığı, temizlettirdiği, öğüttürdüğü, pişirttirdiği gibi, Cenab-ı Hak da hayat için lâzım olan levazımatı küre-i arz ofisinde yaratıp cem'ettikten sonra, o erzakın toplanmasını ve sair ahvalini insana yaptırır ki, insana bir meşguliyet, bir eğlence olsun ve atalet, betalet azabından kurtulsun."*  
> — **Bediüzzaman Said Nursi, Mesnevi-i Nuriye (Hubab Risalesi, S. 224)**

Bu proje, Bediüzzaman Said Nursi'nin ortaya koyduğu **"Rızık, Çalışma ve Meşguliyet Paradoksu"**nu hem klasik İslami tefekkür (Ehl-i Sünnet, Tasavvuf, İbn Haldun) hem de modern bilişsel bilim (Karl Friston'ın *Active Inference* ve *Free Energy Principle* teorisi) zaviyesinden matematiksel ve nesne yönelimli bir simülasyon ortamına aktarır.

### Çözümlenen Varoluşsal Sorular:
1. **Rızık mutlak olarak garanti ise insan neden çalışmak zorundadır?**
2. **Neden ekmek ağaçlardan hazır somunlar halinde pişmiş olarak sarkmaz veya gökten hazır inmez?**
3. **Eylemsizlik (atalet) neden insan zihninde ve bedeninde derin bir varoluşsal azap ve depresif entropi üretir?**
4. **Çalışmak (sa'y) bir ceza mıdır, yoksa varoluşun tadına varılması için lütfedilmiş fıtri bir meşguliyet ve "eğlence" midir?**
5. **İnsanın emeği (kesb) ile Yaratıcı'nın yaratması (halk) arasındaki niceliksel ve niteliksel oran nedir?**
6. **Toplumsal infak ve şükür bereket doğururken, mülkiyet hırsı ve istifçilik neden çürüme ve anksiyete doğurur?**

---

## 🏛️ Kâinat İşletim Sistemi ve 4 Katmanlı Mimari

Simülasyon, kâinatı hiyerarşik ve birbiriyle geri beslemeli çalışan 4 ana katman halinde modeller:

```mermaid
flowchart TD
    subgraph HUKUMET ["🏛️ 1. HÜKÜMET-İ EZELİYE (Rezzâk-ı Mutlak / Sâni-i Zülcelâl)"]
        H1["Hayat Bahşetme ve Yaşamsal Güvence (Rezzakiyet Kotası)"]
        H2["Kozmik Girdiler: Güneş Füzyonu, Hidrolojik Yağmur Kargosu, DNA Kodu"]
        H3["Rahmet ve Bereket Regülasyonu (Şükür Çarpanı)"]
    end

    subgraph ESBAB ["🌐 2. ESBAB PERDESİ (Fiziksel Kanunlar ve Sünnetullah)"]
        E1["Termodinamik Mevsimler (İlkbahar -> Yaz -> Sonbahar -> Kış)"]
        E2["Rüzgar Akımları, Atmosferik Nem ve Toprak Mikrobiyotası"]
        E3["İzzet Muhafazası: Kudret ile İnsan Arasındaki Nedensellik Perdesi"]
    end

    subgraph OFIS ["🏢 3. KÜRE-İ ARZ OFİSİ (Biyosfer ve Lojistik Ambarı)"]
        O1["🌾 1. Tarla: Tohum & Başak Rezervi"]
        O2["📦 2. Ambar: Ham Mahsul Depolama"]
        O3["✨ 3. Elek: Temizleme & Ayıklama"]
        O4["⚙️ 4. Değirmen: Kinetik Öğütme & Un"]
        O5["🔥 5. Fırın: Hamur Yoğurma & Ekmek"]
        O6["🍞 6. Sofra: Tüketim, Şükür & İntifa"]
        O7["🤝 Sosyal Dayanışma: İnfak Havuzu & İsraf Takibi"]
    end

    subgraph ASKER ["👤 4. ASKER AGENTLER (İnsan / Bilişsel Edge Node)"]
        A1["Kesb (Cüz'i İrade, Tercih ve Emek)"]
        A2["Meşguliyet Terapisi & Flow State ('Eğlence')"]
        A3["Aktif İnference: Tahmin Hatası ve Serbest Enerji Minimizasyonu"]
        A4["Varoluşsal Denge: Sekine ve Şükür"]
    end

    HUKUMET -->|Halk-ı Hak %99.9 Kozmik Enerji| ESBAB
    ESBAB -->|Çevresel Parametreler & Mevsim Akışı| OFIS
    ASKER -->|Kesb-i Kul %0.1 Tetikleme & Efor| OFIS
    OFIS -->|Nimet, Rızık & Yaşamsal İdame| ASKER
    ASKER -.->|Şükür ve İnfak Geri Beslemesi| HUKUMET
    OFIS -.->|İsraf ve Telef Entropisi| ESBAB
```

### Katman Tanımları ve İşlevleri:

| Katman | Ontolojik Karşılık | Fonksiyonu ve Simülasyon Görevi |
| :--- | :--- | :--- |
| **1. Hükümet** | Sâni-i Zülcelâl (Rezzak-ı Kerim) | Hayatı yoktan var eder. Güneş füzyonunu, hidrolojik çevrimi ve buğday tohumundaki 17.000.000.000 baz çiftlik genetik şifreyi mutlak kudretiyle yaratır. |
| **2. Esbab Perdesi** | Fiziksel Kanunlar (Sünnetullah) | Aklın nazarında kudretin izzetini korur. İnsana eylem yapabileceği, neden-sonuç bağı kurabileceği öngörülebilir bir fiziksel matris (mevsimler, değirmen rüzgarı, sıcaklık) sunar. |
| **3. Küre-i Arz Ofisi** | Dünya Biyosferi & Lojistik Ağı | Gezegen ölçeğindeki ambar, elek, değirmen ve fırın lojistiği. Erzak burada potansiyel halden kinetik ve tüketilebilir hale getirilir. |
| **4. Asker (Ajan)** | İnsan (Halife-i Zemin) | Rızkı yoktan var etmez. Verilen hammaddeleri taşır, eler, öğütür ve pişirir. Bu sayede can sıkıntısından kurtulur, canlılığını korur ve şükürle tekamül eder. |

---

## 🧬 Kesb-i Kul vs. Halk-ı Hak: Enerji Termodinamiği

Bir somun ekmeğin meydana gelebilmesi için kâinatta harekete geçen kuvvetler incelendiğinde insanın emeği (kesb) ile Yaratıcı'nın tasarrufu (halk) arasındaki dehşetli oran gün yüzüne çıkar:

```
                            [ BİR SOMUN EKMEK ]
                                    │
         ┌──────────────────────────┴──────────────────────────┐
         ▼                                                     ▼
   Halk-ı Hak (%99.9+)                                  Kesb-i Kul (%0.1)
   ───────────────────                                  ─────────────────
   • Güneş çekirdek füzyonu (1.5x10^7 K)                • Tohumu avuçla toprağa saçmak
   • Dünyanın 23.5° eksen eğikliği ve mevsimler         • Orakla başağı biçmek
   • Okyanus buharlaşması & yağmur kargo filoları       • Değirmen bendine suyu salmak
   • Topraktaki milyarlarca mikoriza ve bakteri         • Hamura maya katıp fırına sürmek
   • Buğday tohumundaki DNA & fotosentez sentezi        • Sofraya oturup lokmayı çiğnemek
```

### Matematiksel Enerji Oranı:
$$\text{Kesb Oranı} = \frac{W_{\text{kesb}}}{W_{\text{halk}} + W_{\text{kesb}}} \times 100 \approx 0.1\%$$

$$\text{Bereket Çarpanı} = \frac{W_{\text{halk}}}{\max(1, W_{\text{kesb}})} \approx 1000\times$$

İnsan bu denklemde fabrikanın sahibi veya enerjinin üreticisi değil; yalnızca **düğmeye basan operatör** mesabesindedir. Kulun cüz'i iradesi ve çabası (kesb), ilahi sonsuz kudret hazinelerinin kapısını açan bir **şifre anahtarı**dır.

> *"Biz sadece toprağı süren, tohumu atan ve fırını yakan ameleleriz. Tohumu karanlık toprak altında çatlatıp boy attıran, güneş ışığını glikoza çeviren ve yağmuru kargo filosu gibi indiren Hükümet-i Ezeliyedir."*

---

## ⚡ Atalet Azabı ve Varoluşsal Entropi (Mevt-i Müteharrik)

Bediüzzaman Said Nursi'nin ontolojisinde eylemsizlik (atalet), sadece tembellik değil; **"vücud içinde adem"** (varlık içinde yokluk) ve **"mevt-i müteharrik"** (hareketli ölüm) olarak tanımlanır.

### Neden Atalet Bir Azaptır?
1. **Biyolojik ve Nörolojik Boyut:** İnsan beyni dopamin, serotonin ve endorfin ödül mekanizmalarını hedef odaklı çaba (teleolojik eylem) üzerine kurgulamıştır. Hiçbir iş yapmayan bir insanın duyusal girdileri (sensory input) körelir, prefrontal korteks amaçsızlık bunalımına girer.
2. **Termodinamik Boyut:** Yaşayan organizmalar negatif entropi ($-\Delta S$) tüketerek nizamlarını korurlar (Schrödinger, *What is Life?*). Hareketsizlik, sistemin termodinamik ve psikolojik entropisinin patlamasına sebep olur.
3. **Eğlence Olarak Sa'y:** Metinde geçen *"insana bir meşguliyet, bir eğlence olsun"* ifadesi, çalışmanın bir ceza değil; aksine can sıkıntısı cehenneminden insanı kurtaran bir **ruhsal terapi** olduğunu gösterir.

### Atalet Entropisi Formülasyonu:
$$S_{\text{atalet}} = \ln\left(1 + 10 \cdot \frac{\text{Atalet}}{\max(1, \text{Canlılık})}\right)$$

Boş kalan ajanın canlılığı düşerken, iç entropisi logaritmik olarak tırmanır. Birey, rızık sıkıntısı çekmese dahi derin bir anlamsızlık buhranına sürüklenir.

> *"Durgun su çabuk kokar ve bozulur; hareket eden, çağıldayan akarsu ise her daim pak ve diridir."*  
> — **İbn Haldun, Mukaddime**

---

## 🧠 Bilişsel Sibernetik: Aktif İnference ve Serbest Enerji

Modern hesaplamalı nörobilimin en güçlü çerçevelerinden biri olan **Karl Friston'ın Serbest Enerji Prensibi (Free Energy Principle - FEP)** ve **Aktif İnference (Active Inference)** yaklaşımı, Mesnevi-i Nuriye'deki bu teoremi sibernetik olarak kanıtlar:

```
                  ┌────────────────────────────────────────┐
                  │    İÇSEL ÜRETİCİ MODEL (ZİHİN)         │
                  │       p(o, s) - Beklentiler ve İnançlar│
                  └───────────────────┬────────────────────┘
                                      │
                         Markov Battaniyesi (Duyusal / Eylemsel)
                                      │
                  ┌───────────────────┴────────────────────┐
                  │   EYLEM (Sa'y & Kesb)                 │
                  │   - Tohum ekme, taşıma, öğütme, pişirme│
                  └───────────────────┬────────────────────┘
                                      │
                                      ▼
                  ┌────────────────────────────────────────┐
                  │     ÇEVRE (Küre-i Arz Ofisi)           │
                  │   - Dokunma, un kokusu, ekmek lezzeti   │
                  └───────────────────┬────────────────────┘
                                      │
                         Duyusal Geri Bildirim (Sensory Input)
                                      ▼
                  Tahmin Hatasının Minimizasyonu (F ↓)
```

### Varyasyonel Serbest Enerji Denklemi:
$$F = D_{KL}\big(q(\theta) \parallel p(\theta)\big) - \mathbb{E}_q\big[\ln p(o \mid \theta)\big] = \text{Karmaşıklık} - \text{Doğruluk}$$

- **Atalet Halinde:** Eylem sıfırlanır, duyusal geri bildirim kesilir. İç model dış dünyayı doğrulayamaz. Tahmin hatası birikir, serbest enerji ($F$) patlar $\rightarrow$ Varoluşsal bunalım, anksiyete, depresyon.
- **Sa'y Döngüsünde (Epistemic & Pragmatic Foraging):** İnsan buğdayı taşırken kas dokunma hissi alır; değirmende taşın sesini duyar; fırında taze pişmiş ekmeğin kokusunu koklar. Sürekli duyusal teyit alan beyin, tahmin hatasını minimize eder, serbest enerji düşer ($F \to \min$) ve zihin huzur/akış (flow) haline girer.

Çalışmak, insan beyninin kâinatla kurduğu en temel **bilişsel arayüz**dür.

---

## 🌾 Küre-i Arz Ofisi: 6 Aşamalı Lojistik Döngü

Sistem, bir buğday tanesinin sofraya geliş serüvenini 6 ardışık lojistik istasyon üzerinden modeller:

```
[ TOHUM EKİMİ ] ──> [ TARLA REZERVİ ] ──> [ AMBAR NAKLİ ]
  (Cüz'i İrade)      (Halk-ı Hak %99.9)      (Taşıma Sa'yı)
                                                  │
                                                  ▼
[ SOFRA & İNTİFA ] <── [ FIRIN OCAĞI ] <── [ YEL DEĞİRMENİ ] <── [ TEMİZLEME ELEĞİ ]
 (Şükür & Yenilenme)    (Ateşte Pişirme)    (Kinetik Öğütme)     (Samanı Ayıklama)
```

1. **🌾 Tarla İstasyonu (Tohum & Başak):** Asker tohumu saçar. Hükümet'in kozmik enerjisi (güneş ve yağmur) 1 tohumdan 70 ila 700 başak yaratır.
2. **📦 Ambar İstasyonu (Taşıma & Nakil):** Olgunlaşan ekin tarladan sırtta veya sepetlerde ofis ambarına taşınır (Bedensel meşguliyet).
3. **✨ Elek İstasyonu (Ayıklama & Tasfiye):** Ham mahsul elenir, saman ve çöp ayrılır; %85 saf buğday elde edilir (Zihinsel odaklanma).
4. **⚙️ Yel Değirmeni İstasyonu (Kinetik Öğütme):** Sebepler perdesindeki rüzgar akımıyla değirmen taşları döner, sert buğday taneleri yumuşak una dönüşür (Ritmik huzur).
5. **🔥 Fırın İstasyonu (Yoğurma & Pişirme):** Un suyla mayalanır, odun ateşinde ekmek pişirilir. 1 kg undan ~1.3 kg taze ekmek çıkar (Üretim neşesi).
6. **🍞 Sofra İstasyonu (Tüketim, Şükür & İntifa):** Hazır rızık afiyetle yenir, Rezzak-ı Kerim'e hamd edilir. Canlılık tazelenir.

---

## 🎭 5 Büyük Felsefi Arketip ve Mukayese Matrisi

Simülasyonda insanların varoluşa, çalışmaya ve rızka bakışını temsil eden **5 temel felsefi ekol** simüle edilir:

| Metrik / Nitelik | 💤 Zeyd (Cebriye / Atalet) | ⚡ Amr (Mutezile / Hırs) | 📦 Karun (Tekasür / İstifçi) | 🛡️ Salih (Sünnetullah / İtidal) | 🌾 Şakir (Fütüvvet / İnfak) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Temel Felsefe** | Tembel tevekkül, sebepleri terk | Şirk-i esbab, "ben yarattım" | Mülk benimdir, tekasür | Kesb kuldan, Halk Hak'tan | Rızık emanettir, infak berekettir |
| **Çalışma Arzusu** | %5 (Neredeyse sıfır) | %100 (Çılgınca/durmaksızın) | %95 (Aşırı biriktirici) | %80 (Dengeli ve nizamlı) | %85 (Şevkle ve neşeyle) |
| **Tevekkül Derecesi**| %95 (Pasif/sahte tevekkül) | %5 (Sıfıra yakın) | %0 (Tamamen esbaba tapar) | %90 (Hakiki tevekkül) | %98 (Zirve tevekkül ve rıza) |
| **İnfak / Paylaşım** | %0 (Başkasına bağımlı) | %0 (Kendi tüketir) | %0 (Asla paylaşmaz) | %15 (Dengeli zekat/infak) | **%40 (Yüksek diğerkâmlık)** |
| **Atalet Azabı** | **100.0 (Maksimum buhran)**| 0.0 | 0.0 | 0.0 | 0.0 |
| **Varoluşsal Kaygı** | 100.0 (İçsel çöküş) | **100.0 (Burnout/stres)** | **100.0 (Mülk korkusu)** | 0.0 (Huzur) | **0.0 (Sıfır endişe)** |
| **Huzur / Sekine** | 0.0 | 10.0 | 0.0 | 95.0 | **100.0 (Tam itminan)** |
| **Free Energy ($F$)**| **95+ (Entropi patlaması)**| 1.45 (Karmaşıklık cezası) | 1.50 | 0.70 (Düşük) | **0.50 (Minimum serbest enerji)**|
| **Nihai Akıbet** | *Mevt-i müteharrik (Canlı ölü)* | *Tükenmişlik ve rızık korkusu* | *Mahsulü çürür, yalnız ölür* | *Sıhhatli, dinç ve mutmain* | *Bereket şampiyonu, toplumun direği* |

---

## 🤝 İnfak, İsraf ve Şükür-Bereket Dinamiği

Bediüzzaman'ın **İktisat Risalesi** ve Kur'an-ı Kerim'in iktisadi ilkeleri simülasyona matematiksel bir kural olarak işlenmiştir:

> *"Andolsun, eğer şükrederseniz elbette size (nimetimi) artırırım. Ve eğer nankörlük ederseniz, şüphesiz azabım çok şiddetlidir."*  
> — **Kur'an-ı Kerim, İbrahim Suresi: 7**

> *"Mallarını Allah yolunda harcayanların durumu, yedi başak bitiren ve her başağında yüz dane bulunan bir tohum gibidir."*  
> — **Kur'an-ı Kerim, Bakara Suresi: 261**

### İki Karşıt Toplumsal Dinamik:
1. **İstifçilik ve İsraf (Karun Paradigması):** Rızkı tekelinde toplayıp dolaşıma sokmayan ajanın ambarındaki buğday böceklenir, fırındaki ekmeği küflenir (`entropik_bozulma_adimi`). İsraf arttıkça kâinat sistemindeki bereket katsayısı düşer.
2. **İnfak ve Şükür (Şakir Paradigması):** Kazandığı rızkın fazlasını toplumun ortak "İnfak Havuzu"na bağışlayan ajanın hareketi, Sünnetullah gereğince Hükümet katında **"Bereket Çarpanı"**nı $1.0\times$'dan $2.5\times$'a kadar fırlatır. Tembellik veya hastalık sebebiyle düşkün kalmış askerler de bu havuzdan beslenerek ölümden kurtulur.

---

## 📐 Matematiksel ve Sibernetik Formülasyon Kütüphanesi

Simülasyon motorunun arkasındaki matematiksel çekirdek 7 temel denklemden oluşur:

### 1. Kozmik Girdi ve Halk Enerjisi
$$E_{\text{halk}}(t) = I_{\text{gunes}}(t) + 5 \cdot Q_{\text{yagmur}}(t) + \sum \big(N_{\text{tohum}} \cdot 70 \cdot B_{\text{toprak}} \cdot K_{\text{sukur}}\big)$$

### 2. Atalet Entropisi (Psychological Idleness Entropy)
$$S_{\text{atalet}} = \ln\left(1 + 10 \cdot \frac{\text{Atalet}}{\max(1, \text{Canlılık})}\right)$$

### 3. Huzur ve Sekine İndeksi
$$\text{Sekine} = \big(0.4 \cdot \text{Canlılık} + 0.6 \cdot \text{Meşguliyet}\big) \cdot \left(1 - \frac{\text{Kaygı}}{120}\right) \cdot \left(0.5 + 0.5 \cdot \text{Tevekkül}\right)$$

### 4. Varyasyonel Serbest Enerji (Free Energy Principle)
$$F(t) = D_{KL}\big(q(\theta) \parallel p(\theta)\big) - \mathbb{E}_q\big[\ln p(o \mid \theta)\big]$$

### 5. Bereket Katsayısı (Donation & Gratitude Multiplier)
$$K_{\text{bereket}} = 1.0 + 1.5 \cdot \left(1 - \exp\left(-2.5 \cdot \frac{\text{İnfak}}{\max(1, \text{Tüketim})}\right)\right)$$

### 6. Gini Eşitsizlik Katsayısı
$$G = \frac{\sum_{i=1}^n \sum_{j=1}^n |x_i - x_j|}{2n^2 \bar{x}}$$

### 7. Varoluşsal Kalite Skoru (Total Existential Wellness)
$$W_{\text{varoluş}} = 0.45 \cdot \text{Canlılık} + 0.55 \cdot \text{Huzur} - 5.0 \cdot F - 0.3 \cdot S_{\text{atalet}}$$

---

## 🧪 5 Bilimsel ve Felsefi Simülasyon Deneyi

Depo, komut satırından tek satırla çalıştırılabilen 5 kapsamlı laboratuvar deneyi içerir:

### Deney 1: Atalet Azabı vs. Sa'y Hayatı (`atalet`)
Tembel bir ajan (Zeyd) ile çalışan bir ajanın (Salih) 40 adımlık yaşam seyrini kıyaslar. Zeyd'in hazır ekmek yemesine rağmen can sıkıntısından nasıl çöktüğünü, Salih'in ise yoruldukça nasıl dirildiğini gösterir.
```bash
python -m kure_i_arz.cli scenario atalet
```

### Deney 2: Kesb-i Kul vs. Halk-ı Hak Enerji Bilançosu (`kargo`)
100 somun ekmek üretmek için harcanan insan kas gücü (kesb) ile güneş, su döngüsü ve biyosferin harcadığı kudreti (halk) ölçer. İnsanın payının %0.1 civarında olduğunu ispatlar.
```bash
python -m kure_i_arz.cli scenario kargo
```

### Deney 3: Üç Yol Mukayesesi (`uc-yol`)
Atalet (Cebriye), Hırs (Mutezile) ve İtidal (Sünnetullah) yaklaşımlarının aynı ofis koşullarında eşzamanlı turnuvasıdır.
```bash
python -m kure_i_arz.cli scenario uc-yol
```

### Deney 4: İnfak ve Bereket vs. İstifçilik ve İsraf (`infak`)
Şakir (İnfak ehli), Karun (İstifçi) ve düşkün Zeyd'in toplumsal simülasyonu. İstiflenen ekmeğin çürümesi, infak edilen ekmeğin ise bereket çarpanıyla toplumu ihya etmesi gözlemlenir.
```bash
python -m kure_i_arz.cli scenario infak
```

### Deney 5: Karl Friston Aktif İnference Bilişsel Deneyi (`active-inference`)
Ajanların duyusal kestirim hataları, epistemik doyumları ve serbest enerji ($F$) eğrileri bilişsel sibernetik telemetrisiyle raporlanır.
```bash
python -m kure_i_arz.cli scenario active-inference
```

---

## 💻 Kurulum ve Kapsamlı CLI Kullanım Kılavuzu

Proje sıfır dış bağımlılıkla (saf Python standart kütüphanesi) çalışabilir. Görsel testler ve web paneli için hiçbir ekstra paket kurulumu zorunlu değildir.

### 1. Depoyu Klonlayın
```bash
git clone https://github.com/bahattinyunus/kure-i-arz-ofisi.git
cd kure-i-arz-ofisi
```

İsteğe bağlı olarak paketi kurup `kure-sim` komutunu kullanabilirsiniz:
```bash
pip install -e ".[dev]"
kure-sim --version
```

### 2. Standart Simülasyon Koşusu (`run`)
İstediğiniz adım sayısı kadar temel simülasyonu çalıştırın:
```bash
python -m kure_i_arz.cli run --steps 40

# Tohumlu stokastik hava modeli (rüzgar, sıcaklık, nem dalgalanmaları; tekrarlanabilir)
python -m kure_i_arz.cli run --steps 40 --seed 42
```
`--seed` verilmezse simülasyon tamamen deterministiktir. Aynı tohum her zaman aynı sonucu üretir.

### 3. Felsefi Senaryoları Çalıştırma (`scenario`)
```bash
# 1. Atalet vs Sa'y
python -m kure_i_arz.cli scenario atalet

# 2. Kesb vs Halk Enerji Oranı
python -m kure_i_arz.cli scenario kargo

# 3. Üç Yol Mukayesesi
python -m kure_i_arz.cli scenario uc-yol

# 4. İnfak, Şükür ve Bereket Deneyi
python -m kure_i_arz.cli scenario infak

# 5. Karl Friston Active Inference Analizi
python -m kure_i_arz.cli scenario active-inference

# Adım sayısını değiştirme ve takma adlar (ör. friston, bereket, kesb)
python -m kure_i_arz.cli scenario friston --steps 100
```

### 4. 5 Büyük Arketip Turnuvası (`benchmark`)
5 arketipi (Zeyd, Amr, Salih, Karun, Şakir) kıyasıya yarıştırıp en yüksek varoluşsal denge skorunu belirleyin:
```bash
python -m kure_i_arz.cli benchmark --steps 50 --seed 7
```

### 5. Simülasyon Verisini Dışa Aktarma (`export`)
```bash
# Özet bilanço (JSON)
python -m kure_i_arz.cli export --steps 100 --output simulasyon_raporu.json

# Adım adım tam geçmişle birlikte JSON
python -m kure_i_arz.cli export --steps 100 --history --output tam_gecmis.json

# Her adım × her asker için bir satır içeren CSV (pandas/Excel analizi için)
python -m kure_i_arz.cli export --steps 100 --format csv --output telemetri.csv

# Standart çıktıya yazdırma
python -m kure_i_arz.cli export --format csv --output -
```

### 6. Etkileşimli Görsel Web Dashboard Sunucusunu Başlatma (`web`)
```bash
python -m kure_i_arz.cli web --port 8080
```
*(Tarayıcınız otomatik olarak açılacaktır. İsterseniz `--no-browser` bayrağı ile tarayıcı açılışını kapatabilirsiniz.)*

### 7. Arketip Seçimi ve Özel Strateji
Kısa adlar: `atalet`, `hirs`, `itidal`, `karun` (`istifci`), `infak` (`sukr`).
```bash
python -m kure_i_arz.cli run --archetypes atalet,itidal,infak
python -m kure_i_arz.cli run --archetypes itidal,ozel:calisma_istegi=0.6,tevekkul_derecesi=0.9
```
Özel stratejide belirtilmeyen parametreler itidal değerlerini alır. Beş parametre de
`[0, 1]` aralığındadır: `calisma_istegi`, `tevekkul_derecesi`, `esbab_bagliligi`,
`kaygi_egilimi`, `infak_orani`. Parametrik davranışta az çalışma atalet, aşırı çalışma
tükenmişlik getirir; tevekkül kaygıyı azaltır, infak paylaşımı artırır. Eski presetler değişmez.

### 8. Monte Carlo ve Duyarlılık Analizi
```bash
python -m kure_i_arz.cli montecarlo --runs 100 --steps 40 --seed 1
python -m kure_i_arz.cli montecarlo --runs 5 --archetypes itidal,ozel:calisma_istegi=0.3 --json
python -m kure_i_arz.cli sweep --param calisma_istegi --values 0:1:0.1 --steps 40
python -m kure_i_arz.cli sweep --param tevekkul_derecesi --values 0,0.25,0.5,0.75,1 --base itidal --json
```
Monte Carlo tohumları `seed + tekrar indeksi` ile türetilir (varsayılan taban 42).
Sonuçlar her ajan için varoluş skoru, canlılık, huzur, serbest enerji ve kesbin
ortalama, örneklem standart sapması, min/maks ve normal yaklaşımla %95 ortalama güven
aralığını içerir; tek tekrarda sapma sıfır kabul edilir. Sweep her değeri ayrı dünyada
aynı tohumla parametrik davranış üzerinden sınar; eşitlikte ilk optimum seçilir.

### 9. JSON Deney Dosyası ve Markdown Raporu
```bash
python -m kure_i_arz.cli run --config examples/deney.json
python -m kure_i_arz.cli montecarlo --config examples/deney.json --runs 10 --json
python -m kure_i_arz.cli report --config examples/deney.json --steps 80 --output rapor.md
python -m kure_i_arz.cli report --steps 40 --seed 7
```
JSON dosyasında tüm alanlar isteğe bağlıdır: `steps` (pozitif tam sayı), `seed`
(tam sayı), `baslangic_tarla` (negatif olmayan sayı), `comertlik` (pozitif sayı),
`archetypes` (boş olmayan liste). Liste elemanları kısa ad, `{"ad":"Salih","tip":"itidal"}`
veya `{"ad":"Deneyci","calisma_istegi":0.6}` olabilir. `tip` ve özel parametreler
aynı nesnede birleştirilmez; ajan adları ve JSON alanları benzersiz olmalıdır.
Açık CLI bayrakları dosyayı geçersiz kılar (`--steps`, `--seed`, `--archetypes`,
`--baslangic-tarla`, `--comertlik`). Run/report varsayılan tarlası 1200, Monte Carlo
tarlası 2000; cömertlik 1'dir. Dosya olmadan run/report üç, Monte Carlo beş preset kullanır.
Rapor stdout'a veya `--output` dosyasına parametreler, sıralı son durum tablosu,
Kesb/Halk, bereket/Gini/israf ve ajan başına canlılık/huzur zaman izlerini yazar.
Unicode izler sabit 0–100 ölçeğinde en çok 60 karakterdir.

---

## 🌐 Etkileşimli Görsel Web Paneli (Canvas Engine)

Web paneli ([`web/index.html`](web/index.html)), tarayıcıda doğrudan çalışan etkileyici bir HTML5 Canvas fizik ve parçacık motoruna sahiptir:

```
┌────────────────────────────────────────────────────────────────────────┐
│                        HÜKÜMET-İ EZELİYE                               │
│            [ GÜNEŞ FÜZYONU ]           [ BULUT KARGO FİLOSU ]          │
│                   │                               │                    │
│                   ▼                               ▼                    │
│   ~~~~~~~~~~~~~~~~~~~~ ESBAB & MEVSİMLER PERDESİ ~~~~~~~~~~~~~~~~~~~~  │
│                                                                        │
│   [ 🌾 TARLA ]   [ 📦 AMBAR ]   [ ⚙️ DEĞİRMEN ]   [ 🔥 FIRIN ]  [ 🍞 SOFRA ]
│    Buğday Başak   Saman Elek      Kinetik Taş      Taze Ekmek    Şükür Meclisi
│                                                                        │
│   👤 Salih (İtidal)   👤 Şakir (İnfak)   👤 Karun (İstif)   👤 Zeyd (Atıl)
└────────────────────────────────────────────────────────────────────────┘
```

### Öne Çıkan Arayüz Özellikleri:
- **Kozmik Işıma ve Parçacık Sistemi:** Güneş fotonları, yağmur damlaları ve mevsim geçişleri eşzamanlı render edilir.
- **Canlı Çalışan Makineler:** Rüzgar şiddetine göre dönen yel değirmeni ve alevleri titreşen ekmek fırını animasyonu.
- **5 Arketip Canlı Geçişi:** Tek tıkla Salih, Şakir, Karun, Zeyd, Amr veya 5'li karşılaştırma moduna geçebilme.
- **Kapsamlı Telemetri Barları:** Canlılık, Atalet Azabı, Meşguliyet Neşesi, Stres/Kaygı, Sekine ve Friston Serbest Enerjisi ($F$).
- **İnfak Havuzu & İsraf Sayaçları:** Toplumun dayanışma sandığı ve çürüyen israf miktarı anlık izlenir.
- **Hikmet & Vecize Akışı:** Said Nursi, Mevlana, İbn Haldun, İbn Arabi ve Yunus Emre sözleriyle bezeli canlı olay günlüğü.
- **Tam Çift Dilli Altyapı:** Tek tuşla Türkçe (TR) ve İngilizce (EN) geçişi.

---

## 📂 Proje Dizin Yapısı & Modüler Mimari

```
kure-i-arz-ofisi/
├── kure_i_arz/                       # Python Simülasyon Çekirdeği
│   ├── ontology/                     # Felsefi ve Ontolojik Varlık Modelleri
│   │   ├── __init__.py
│   │   ├── hukumet.py                # Rezzak-ı Kerim, Kozmik Kaynak, Rezzakiyet Kotası
│   │   ├── esbab.py                  # Sebepler Perdesi, Termodinamik Mevsimler
│   │   ├── ofis.py                   # Küre-i Arz Ofisi: Tarla, Ambar, Değirmen, Fırın, İnfak
│   │   ├── asker.py                  # İnsan/Ajan: Bilişsel durum, eylem döngüsü, infak
│   │   └── archetypes.py             # 5 Temel Arketip (Zeyd, Amr, Salih, Karun, Şakir)
│   ├── simulation/                   # Simülasyon ve Hesaplamalı Modeller
│   │   ├── __init__.py
│   │   ├── engine.py                 # Zaman adımı orkestrasyon motoru & olay kaydedici
│   │   ├── metrics.py                # Atalet entropisi, Sekine, Gini, Bereket, İsraf metrikleri
│   │   ├── analysis.py               # Monte Carlo, güven aralığı, parametrik tarama
│   │   ├── report.py                 # Markdown deney raporu ve Unicode zaman izleri
│   │   └── active_inference.py       # Karl Friston Varyasyonel Serbest Enerji hesaplayıcısı
│   ├── scenarios/                    # Felsefi ve Bilimsel Laboratuvar Deneyleri
│   │   ├── __init__.py
│   │   ├── atalet_vs_say.py          # Deney 1: Atalet azabı vs. Sa'y hayatı
│   │   ├── kargo_ve_kesb.py          # Deney 2: Kesb-i kul (%0.1) vs. Halk-ı Hak (%99.9)
│   │   ├── uc_yol_mukayesesi.py      # Deney 3: Üç felsefi yol turnuvası
│   │   ├── infak_ve_bereket.py       # Deney 4: İnfak ve bereket vs. İstifçilik ve israf
│   │   └── aktif_inference_analizi.py# Deney 5: Bilişsel sibernetik & Markov blanket deneyi
│   ├── config.py                     # JSON deney yapılandırması ve doğrulama
│   └── cli.py                        # Komut Satırı Arayüzü (CLI & Web Sunucusu)
├── examples/deney.json               # Yapılandırılmış deney örneği
├── web/                              # Etkileşimli Görsel Web Arayüzü
│   ├── index.html                    # Tailwind CSS, cam paneller ve modern dashboard
│   ├── app.js                        # HTML5 Canvas parçacık motoru, animasyonlar & telemetri
│   └── style.css                     # Kozmik karanlık tema, nebevi tipografi ve efektler
├── tests/                            # Otomatik Kalite Güvence ve Test Paketi
│   ├── test_ontology.py              # Ontoloji birim testleri (Hükümet, Esbab, Ofis, Asker)
│   ├── test_simulation.py            # Motor, metrikler ve Active Inference testleri
│   ├── test_scenarios.py             # 5 felsefi senaryonun entegrasyon testleri
│   ├── test_invariants.py            # Uzun koşu sınır/korunum invariantları (5 arketip)
│   ├── test_engine_export.py         # Tohum determinizmi, JSON/CSV dışa aktarım, doğrulama
│   ├── test_analysis.py              # İstatistik, parametrik duyarlılık ve preset regresyonu
│   ├── test_config_report.py         # JSON doğrulama, öncelik ve Markdown raporu
│   └── test_cli.py                   # CLI komutları, takma adlar ve argüman doğrulama
├── .github/workflows/tests.yml       # CI: Linux + Windows, Python 3.9–3.13
├── CHANGELOG.md                      # Sürüm notları
├── pyproject.toml                    # Modern Python paket yapılandırması
├── requirements.txt                  # Geliştirme gereksinimleri (pytest)
├── index.html                        # Kök dizinden web arayüzüne yönlendirici
├── LICENSE                           # MIT Lisansı
└── README.md                         # Kapsamlı Dokümantasyon ve Araştırma Raporu
```

---

## 🔬 Testler ve Kalite Kontrol

Proje, yüksek kod kalitesi ve felsefi tutarlılık için **163 birim, entegrasyon ve invariant testi** ile korunmaktadır. Her push ve pull request'te GitHub Actions, testleri Linux ve Windows üzerinde Python 3.9–3.13 ile çalıştırır.

```bash
pip install -e ".[dev]"
python -m pytest -v
```

### Test Kapsamı:
| Dosya | Kapsam |
|---|---|
| `tests/test_ontology.py` | Hükümet, Esbab, Ofis lojistik hattı, arketipler, infak ve israf mekanizması |
| `tests/test_simulation.py` | Motor adımları, özet rapor, ontolojik ve sosyal metrikler, Active Inference |
| `tests/test_scenarios.py` | 5 felsefi senaryonun uçtan uca çalışması |
| `tests/test_invariants.py` | 400 adımlık koşularda tüm durumların [0, 100] aralığında kalması, stokların negatif olmaması, serbest enerjinin sınırlı kalması, Kesb/Halk monotonluğu |
| `tests/test_engine_export.py` | Tohum ile tekrarlanabilirlik, JSON geçmişi, CSV şeması, geçersiz parametre doğrulaması |
| `tests/test_cli.py` | `run`, `scenario` (tüm takma adlar), `benchmark`, `export`, `--version` ve hatalı argümanlar |
| `tests/test_analysis.py` | Monte Carlo, istatistik matematiği, parametrik taramalar ve preset geçmişi |
| `tests/test_config_report.py` | JSON yapılandırma, CLI önceliği, örnek deney ve Markdown raporu |

---

## 📚 Felsefi ve Akademik Kaynakça

Bu simülasyon aşağıdaki klasik tefekkür şaheserleri ve çağdaş bilimsel literatürün sentezidir:

1. **Bediüzzaman Said Nursi:**
   - *Mesnevi-i Nuriye* (Hubab Risalesi, s. 224 — Asker, Ofis ve Erzak Teoremi)
   - *Sözler* (10. Söz — Haşir Risalesi; 24. Söz — Kâinattaki Rızık ve Hikmet Düzeni)
   - *Mektubat* (Atalet ve Sa'y Hakikati, "Atalet mevt-i müteharriktir")
   - *Lem'alar* (19. Lem'a — İktisat ve Kanaat Risalesi)
2. **Karl Friston:**
   - *The Free-Energy Principle: A Unified Brain Theory?* Nature Reviews Neuroscience, 2010.
   - *Active Inference and Epistemic Value.* Cognitive Neuroscience, 2015.
3. **İbn Haldun:**
   - *Mukaddime* (Umran İktisadı, Sa'y ve İnsani Meşguliyetin Zorunluluğu).
4. **İmam el-Gazâlî:**
   - *İhyâu Ulûmi'd-Dîn* (Kitâbu't-Tevekkül ve'l-İktisâb — Çalışma ile Tevekkülün Bütünlüğü).
5. **Mevlânâ Celâleddîn-i Rûmî:**
   - *Mesnevî-i Mânevî* (1. Cilt — Aslan ve Tevekkül Eden Hayvanlar Kıssası).
6. **Muhyiddin İbnü'l-Arabî:**
   - *el-Fütûhâtü'l-Mekkiyye* (Esbab ve Müsebbib Dengesi).
7. **Erwin Schrödinger:**
   - *What is Life?* Cambridge University Press, 1944 (Negatif Entropi ve Biyolojik Düzen).

---

## 📜 Lisans

Bu proje **MIT Lisansı** altında özgürce sunulmuştur. Kodları inceleyebilir, akademik çalışmalarınızda kaynak gösterebilir, kendi araştırmalarınızda veya eğitimlerinizde geliştirebilirsiniz.

> *"Aşk ile yürüyen sırtında dünyayı taşır; aşksız yürüyen beden diye bir ceset taşır."*  
> — **Yunus Emre**

> *"Çalışmak, Hakk'ın takdirine karşı durmak değil; o takdirin bereket kilidini çeviren anahtardır."*  
> — **Mevlânâ Celâleddîn-i Rûmî**

---

<!-- ARAT-DYNAMICS-BRAND -->
<div align="center">

<h3>kure-i-arz-ofisi — SİSTEM TASARIMI</h3>

<p>
  <i>Disiplinler arası sistem düşüncesi ve ileri teknoloji odağında geliştirilen proje.</i>
</p>

<p>
  <a href="https://github.com/ARAT-DYNAMICS">
    <img src="https://img.shields.io/badge/ARAT_DYNAMICS-ENGINEERING-0B1F3A?style=for-the-badge" alt="Arat Dynamics Engineering" />
  </a>
  <a href="https://github.com/bahattinyunus/kure-i-arz-ofisi#readme">
    <img src="https://img.shields.io/badge/PROJECT%20FOCUS-S%C4%B0STEM%20TASARIMI-C8102E?style=for-the-badge" alt="PROJECT FOCUS: SİSTEM TASARIMI" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/OPEN_SOURCE-ARAT_DYNAMICS-1E293B?style=for-the-badge" alt="Open source by Arat Dynamics" />
  </a>
</p>

<p>
  <strong>Building What Comes Next</strong><br/>
  <sub>Tasarım &amp; Mühendislik: <a href="https://github.com/ARAT-DYNAMICS"><strong>Arat Dynamics</strong></a> &nbsp;·&nbsp; <a href="https://github.com/bahattinyunus"><strong>Bahattin Yunus ÇETİN</strong></a></sub>
</p>

<p>
  <sub><a href="https://github.com/bahattinyunus/kure-i-arz-ofisi#readme">↑ Başa Dön</a></sub>
</p>

</div>
<!-- /ARAT-DYNAMICS-BRAND -->
