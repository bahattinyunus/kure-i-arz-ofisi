/**
 * Küre-i Arz Ofisi (Earth Office) Simulation Frontend
 * Rızık, Esbab ve Sa'y Ontolojisi Görsel Motoru
 */

const I18N = {
  tr: {
    appTitle: "KÜRE-İ ARZ OFİSİ",
    appSubtitle: "Rızık, Esbab ve Sa'y Ontolojisi Simülasyonu",
    coreTheorem: "Cenab-ı Hak hayat için lâzım olan levazımatı küre-i arz ofisinde yaratıp cem'ettikten sonra, o erzakın toplanmasını ve sair ahvalini insana yaptırır ki, insana bir meşguliyet, bir eğlence olsun ve atalet azabından kurtulsun.",
    sourceQuote: "Bediüzzaman Said Nursi — Mesnevi-i Nuriye (S. 224)",
    strategyLabel: "Felsefi Yaklaşım / Arketip",
    stratItidal: "İtidal & Sünnetullah (Dengeli Sa'y)",
    stratSakir: "İnfak, Şükür & Fütüvvet (Şakir)",
    stratKarun: "İstifçilik & Tekasür (Karun)",
    stratAtalet: "Atalet & Cebriye (Tembel Tevekkül)",
    stratHirs: "Hırs & Şirk-i Esbab (Aşırı Kaygı)",
    stratCompare: "5 Arketip Eşzamanlı Mukayese",
    controlsTitle: "Zaman ve Akış Kontrolü",
    play: "Başlat",
    pause: "Durdur",
    step: "1 Adım İlerle",
    reset: "Sıfırla",
    speed: "Hız",
    seasonLabel: "Mevsim Döngüsü",
    cosmicProvidence: "HÜKÜMET (Sâni-i Zülcelâl / Rezzak-ı Kerim)",
    cosmicDesc: "Güneş enerjisi, hidrolojik çevrim ve buğday DNA'sını yoktan var eden mutlak kaynak.",
    earthOffice: "KÜRE-İ ARZ OFİSİ (Biyosfer ve Lojistik Ambarı)",
    telemetryTitle: "Varoluşsal & Biyolojik Telemetri",
    vitality: "Canlılık (Hayat)",
    idlenessTorment: "Atalet Azabı (Entropi)",
    laborJoy: "Meşguliyet Neşesi ('Eğlence')",
    anxiety: "Varoluşsal Kaygı (Stres)",
    serenity: "Huzur / Sekine Skoru",
    halkKesbRatio: "Halk (%99.9) vs Kesb (%0.1) Enerji Dengesi",
    divineHalk: "Hakk'ın Yaratması (Halk):",
    humanKesb: "Kulun Çabası (Kesb):",
    freeEnergyLabel: "Variational Free Energy (F)",
    activeInferenceTitle: "Aktif İnference & Bilişsel Denge",
    chronicleTitle: "Hikmet ve Olay Akışı",
    stages: {
      beklemede: "Dinlenme / Bekleme",
      tohum_ekme: "Tohum Ekme (Tercih)",
      toplama: "Tarladan Hasat ve Taşıma",
      tasima: "Ambara Lojistik Nakil",
      temizleme: "Ayıklama ve Saman Eleme",
      ogutme: "Değirmende Un Yapma",
      pisirme: "Fırında Ekmek Pişirme",
      tuketim_ve_sukur: "Sofra, Şükür ve İntifa",
    }
  },
  en: {
    appTitle: "EARTH OFFICE (KÜRE-İ ARZ OFİSİ)",
    appSubtitle: "Ontology of Sustenance, Causality, and Human Labor Simulation",
    coreTheorem: "Just as the government has the soldiers carry, clean, grind, and bake the rations accumulated in warehouses; God Almighty, after creating and gathering all requisites of life in the Earth Office, assigns the collection and preparation of these rations to human beings, so that it may be an occupation, an amusement for them, and deliver them from the torment of idleness.",
    sourceQuote: "Bediuzzaman Said Nursi — Mesnevi-i Nuriye (p. 224)",
    strategyLabel: "Philosophical Mode / Archetype",
    stratItidal: "Equilibrium & Divine Law (True Sa'y)",
    stratSakir: "Generosity, Gratitude & Altruism (Shakir)",
    stratKarun: "Hoarding & Greed (Qarun)",
    stratAtalet: "Fatalistic Idleness (Torment of Inaction)",
    stratHirs: "Hyper-Ambition (Materialist Anxiety)",
    stratCompare: "5-Way Comparative Tournament",
    controlsTitle: "Flow & Temporal Controls",
    play: "Play",
    pause: "Pause",
    step: "Step Forward",
    reset: "Reset",
    speed: "Speed",
    seasonLabel: "Seasonal Cycle",
    cosmicProvidence: "THE SOVEREIGN PROVIDER (Sâni-i Zülcelâl)",
    cosmicDesc: "The ultimate source sustaining solar radiation, hydrological rainfall, and the genetic code of grain.",
    earthOffice: "THE EARTH OFFICE (Biosphere & Logistics Hub)",
    telemetryTitle: "Existential & Cognitive Telemetry",
    vitality: "Vitality (Life Energy)",
    idlenessTorment: "Torment of Idleness (Entropy)",
    laborJoy: "Joy of Occupation ('Amusement')",
    anxiety: "Existential Anxiety (Burnout)",
    serenity: "Tranquility / Serenity Score",
    halkKesbRatio: "Divine Creation (%99.9) vs Human Effort (%0.1)",
    divineHalk: "Divine Creation (Halk):",
    humanKesb: "Human Acquisition (Kesb):",
    freeEnergyLabel: "Variational Free Energy (F)",
    activeInferenceTitle: "Active Inference & Epistemic Drive",
    chronicleTitle: "Wisdom & Event Chronicle",
    stages: {
      beklemede: "Resting / Idle State",
      tohum_ekme: "Sowing Seeds (Intention)",
      toplama: "Harvesting & Gathering",
      tasima: "Logistics to Warehouse",
      temizleme: "Winnowing & Purification",
      ogutme: "Milling Wheat to Flour",
      pisirme: "Baking Bread in Oven",
      tuketim_ve_sukur: "The Feast of Gratitude",
    }
  }
};

let currentLang = "tr";

// Quotes bank for real-time wisdom chronicle
const WISDOM_QUOTES = [
  {
    tr: "Atalet, vücud içinde ademdir, mevt-i müteharriktir (hareketli bir ölümdür). Sa'y ise adem içinde vücuttur.",
    en: "Idleness is non-existence within existence, a walking death. Effort (Sa'y) is existence within non-existence.",
    author: "Bediüzzaman Said Nursi"
  },
  {
    tr: "Çalışmak, gayret etmek, Allah'ın takdirine karşı gelmek değildir; bilakis o takdirin kilidini açmak için anahtarı çevirmektir.",
    en: "Working and striving is not defying destiny; rather it is turning the key to unlock what was ordained.",
    author: "Mevlânâ Celâleddîn-i Rûmî"
  },
  {
    tr: "Durgun su çabuk bozulur; hareket eden, akan su ise her daim temiz ve paktır.",
    en: "Stagnant water spoils quickly; running water remains perpetually pure and fresh.",
    author: "İbn Haldun"
  },
  {
    tr: "Varlıkta sebeplere yapışmak şirktir; sebepleri tamamen terk etmek ise şeriata ve akla aykırıdır.",
    en: "Relying wholly on causes is polytheism; neglecting causes entirely is contrary to divine law and intellect.",
    author: "İbnü'l-Arabî"
  },
  {
    tr: "Aşk ile yürüyen sırtında dünyayı taşır. Aşksız yürüyen beden diye bir ceset taşır.",
    en: "He who walks with love carries the whole world effortlessly; he who walks without love drags a corpse.",
    author: "Yunus Emre"
  },
  {
    tr: "Deveni bağla, sonra tevekkül et.",
    en: "Tie your camel first, then put your trust in God.",
    author: "Hadis-i Şerif"
  }
];

class KureCanvasSimulation {
  constructor(canvasId) {
    this.canvas = document.getElementById(canvasId);
    this.ctx = this.canvas.getContext("2d");
    this.resizeCanvas();
    window.addEventListener("resize", () => this.resizeCanvas());

    this.tick = 0;
    this.isPlaying = true;
    this.speed = 1;
    this.mode = "itidal"; // 'itidal', 'atalet', 'hirs', 'compare'

    // Simulation Data Model
    this.stepCount = 0;
    this.seasonIndex = 0; // 0.0 - 1.0
    this.seasons = ["İlkbahar / Spring", "Yaz / Summer", "Sonbahar / Autumn", "Kış / Winter"];
    this.currentSeasonName = this.seasons[0];

    // Cosmic inputs
    this.sunEnergy = 1000.0;
    this.rainRate = 50.0;
    this.toplamHalk = 5000.0;
    this.toplamKesb = 50.0;

    // Office Warehouses
    this.tarlaWheat = 450.0;
    this.ambarHam = 25.0;
    this.degirmenWheat = 20.0;
    this.unFlour = 15.0;
    this.firinBread = 12.0;
    this.consumedBread = 5.0;
    this.infakHavuzu = 0.0;
    this.toplamIsraf = 0.0;

    // Agents
    this.agents = this.createAgents();

    // Visual particles
    this.particles = [];
    this.initParticles();

    // Event chronicle
    this.chronicle = [];
    this.addChronicle("Simülasyon başlatıldı. Küre-i Arz Ofisi hazırlandı.", "Simulation initialized. Earth office prepared.");

    this.millAngle = 0;
    this.ovenFlame = 0;
  }

  resizeCanvas() {
    this.canvas.width = this.canvas.clientWidth * window.devicePixelRatio;
    this.canvas.height = this.canvas.clientHeight * window.devicePixelRatio;
    this.ctx.scale(window.devicePixelRatio, window.devicePixelRatio);
    this.width = this.canvas.clientWidth;
    this.height = this.canvas.clientHeight;
  }

  createAgents() {
    return [
      {
        id: "itidal",
        name: "Salih (İtidal / Sa'y)",
        color: "#10b981",
        stage: "toplama",
        x: 120,
        y: 0,
        vitality: 85.0,
        idleness: 0.0,
        laborJoy: 65.0,
        anxiety: 5.0,
        serenity: 90.0,
        freeEnergy: 1.2,
        totalWork: 45.0,
        targetStation: "tarla"
      },
      {
        id: "sakir",
        name: "Şakir (İnfak & Şükür)",
        color: "#14b8a6",
        stage: "tuketim_ve_sukur",
        x: 150,
        y: 0,
        vitality: 95.0,
        idleness: 0.0,
        laborJoy: 80.0,
        anxiety: 2.0,
        serenity: 98.0,
        freeEnergy: 0.7,
        totalWork: 50.0,
        targetStation: "sofra"
      },
      {
        id: "karun",
        name: "Karun (İstifçi / Tekasür)",
        color: "#f59e0b",
        stage: "tasima",
        x: 180,
        y: 0,
        vitality: 75.0,
        idleness: 0.0,
        laborJoy: 25.0,
        anxiety: 85.0,
        serenity: 15.0,
        freeEnergy: 3.4,
        totalWork: 90.0,
        targetStation: "ambar"
      },
      {
        id: "atalet",
        name: "Zeyd (Atalet / Cebriye)",
        color: "#6b7280",
        stage: "beklemede",
        x: 60,
        y: 0,
        vitality: 60.0,
        idleness: 65.0,
        laborJoy: 10.0,
        anxiety: 45.0,
        serenity: 25.0,
        freeEnergy: 4.8,
        totalWork: 2.0,
        targetStation: "baraka"
      },
      {
        id: "hirs",
        name: "Amr (Hırs / Mutezile)",
        color: "#ef4444",
        stage: "ogutme",
        x: 220,
        y: 0,
        vitality: 70.0,
        idleness: 0.0,
        laborJoy: 30.0,
        anxiety: 85.0,
        serenity: 20.0,
        freeEnergy: 3.5,
        totalWork: 180.0,
        targetStation: "degirmen"
      }
    ];
  }

  initParticles() {
    this.particles = [];
    // Sun rays and rain droplets
    for (let i = 0; i < 40; i++) {
      this.particles.push({
        x: Math.random() * (this.width || 800),
        y: Math.random() * 150,
        speedY: 1.5 + Math.random() * 2,
        speedX: (Math.random() - 0.5) * 0.8,
        type: Math.random() > 0.4 ? "sun" : "rain",
        size: 2 + Math.random() * 3
      });
    }
  }

  addChronicle(trText, enText) {
    const timeStr = `[Adım ${this.stepCount}]`;
    const quote = WISDOM_QUOTES[Math.floor(Math.random() * WISDOM_QUOTES.length)];
    this.chronicle.unshift({
      time: timeStr,
      tr: trText,
      en: enText,
      quote: quote
    });
    if (this.chronicle.length > 25) this.chronicle.pop();
    this.renderChronicleUI();
  }

  setMode(newMode) {
    this.mode = newMode;
    this.addChronicle(
      `Felsefi Strateji değiştirildi: ${newMode.toUpperCase()}`,
      `Philosophical Strategy shifted to: ${newMode.toUpperCase()}`
    );
    this.updateUI();
  }

  reset() {
    this.stepCount = 0;
    this.seasonIndex = 0;
    this.tarlaWheat = 450.0;
    this.ambarHam = 25.0;
    this.degirmenWheat = 20.0;
    this.unFlour = 15.0;
    this.firinBread = 12.0;
    this.consumedBread = 5.0;
    this.toplamHalk = 5000.0;
    this.toplamKesb = 50.0;
    this.agents = this.createAgents();
    this.addChronicle("Simülasyon sıfırlandı.", "Simulation reset to pristine state.");
    this.updateUI();
  }

  stepSimulation() {
    this.stepCount++;
    this.seasonIndex = (this.stepCount % 40) / 40.0;
    const seasonIdx = Math.floor(this.seasonIndex * 4);
    this.currentSeasonName = this.seasons[seasonIdx];

    // Cosmic replenishment (Hükümet)
    const sunFlux = 800 + 400 * Math.sin(this.seasonIndex * Math.PI * 2);
    const rainFlux = 80 + 40 * Math.cos(this.seasonIndex * Math.PI * 2);
    this.sunEnergy = sunFlux;
    this.rainRate = rainFlux;

    const naturalHalk = sunFlux * 0.5 + rainFlux * 2;
    this.toplamHalk += naturalHalk;

    // Field natural regeneration
    if (this.seasonIndex < 0.5) {
      this.tarlaWheat += naturalHalk * 0.05;
    }

    // Agent decision loop based on active mode
    const activeAgents = this.mode === "compare" 
      ? this.agents 
      : this.agents.filter(a => a.id === this.mode);

    activeAgents.forEach(agent => {
      if (agent.id === "atalet") {
        // Idleness logic: do nothing, wait for bread to arrive
        agent.stage = "beklemede";
        agent.targetStation = "baraka";
        agent.idleness = Math.min(100, agent.idleness + 3.0);
        agent.laborJoy = Math.max(0, agent.laborJoy - 2.5);
        agent.vitality = Math.max(10, agent.vitality - 1.5);
        agent.anxiety = Math.min(100, agent.anxiety + 2.0);
        agent.serenity = Math.max(0, 100 - (agent.idleness + agent.anxiety) / 1.5);
        agent.freeEnergy = Math.min(8.0, agent.freeEnergy + 0.15);

        // Consume if ready from table or solidarity fund
        if (this.firinBread >= 0.5) {
          this.firinBread -= 0.5;
          agent.vitality = Math.min(100, agent.vitality + 1.0);
        } else if (this.infakHavuzu >= 0.5) {
          this.infakHavuzu -= 0.5;
          agent.vitality = Math.min(100, agent.vitality + 1.0);
        }
      } else if (agent.id === "sakir") {
        // Altruism & Gratitude: works balanced, donates surplus
        agent.totalWork += 4.0;
        this.toplamKesb += 4.0;
        agent.idleness = 0;
        agent.anxiety = Math.max(0, agent.anxiety - 3.0);
        agent.laborJoy = Math.min(100, agent.laborJoy + 3.0);
        agent.serenity = Math.min(100, agent.serenity + 2.0);
        agent.freeEnergy = Math.max(0.3, agent.freeEnergy - 0.08);

        // Pipeline and infak
        if (this.tarlaWheat > 10) {
          const harvested = Math.min(this.tarlaWheat, 6.0);
          this.tarlaWheat -= harvested;
          this.firinBread += harvested * 0.8;
          // Donate surplus to charity
          const donation = 1.5;
          this.firinBread = Math.max(0, this.firinBread - donation);
          this.infakHavuzu += donation;
          // Divine blessing bonus
          this.toplamHalk += 25.0;
        }
        agent.stage = "tuketim_ve_sukur";
        agent.targetStation = "sofra";
      } else if (agent.id === "karun") {
        // Hoarding & Greed: piles up without giving; food rots
        agent.totalWork += 6.5;
        this.toplamKesb += 6.5;
        agent.idleness = 0;
        agent.anxiety = Math.min(100, agent.anxiety + 4.0);
        agent.laborJoy = Math.max(5, agent.laborJoy - 2.0);
        agent.serenity = Math.max(0, agent.serenity - 3.0);
        agent.freeEnergy = Math.min(6.5, agent.freeEnergy + 0.12);

        // Heavy hoarding
        const harvested = Math.min(this.tarlaWheat, 10.0);
        this.tarlaWheat -= harvested;
        this.ambarHam += harvested;
        // Spoilage / waste penalty
        if (this.ambarHam > 30.0) {
          const waste = (this.ambarHam - 30.0) * 0.1;
          this.ambarHam -= waste;
          this.toplamIsraf += waste;
        }
        agent.stage = "tasima";
        agent.targetStation = "ambar";
      } else if (agent.id === "hirs") {
        // Hyper-greed: works furiously, believes he creates the food
        agent.totalWork += 8.0;
        this.toplamKesb += 8.0;

        // Pipeline fast-forward
        const harvested = Math.min(this.tarlaWheat, 8.0);
        this.tarlaWheat -= harvested;
        this.ambarHam += harvested * 0.8;
        const milled = Math.min(this.ambarHam, 6.0);
        this.ambarHam -= milled;
        this.unFlour += milled;
        const baked = Math.min(this.unFlour, 5.0);
        this.unFlour -= baked;
        this.firinBread += baked * 1.2;

        agent.targetStation = "firin";
        agent.stage = "pisirme";
        agent.idleness = 0;
        agent.anxiety = Math.min(100, agent.anxiety + 3.0);
        agent.laborJoy = Math.max(10, agent.laborJoy - 1.0);
        agent.vitality = Math.max(15, agent.vitality - 2.0 + 1.5);
        agent.serenity = Math.max(5, 100 - agent.anxiety * 0.9);
        agent.freeEnergy = Math.min(6.0, agent.freeEnergy + 0.08);
      } else {
        // İtidal: Balanced effort & serenity
        agent.totalWork += 3.5;
        this.toplamKesb += 3.5;
        agent.idleness = Math.max(0, agent.idleness - 3.0);
        agent.anxiety = Math.max(0, agent.anxiety - 2.0);
        agent.laborJoy = Math.min(100, agent.laborJoy + 2.5);
        agent.serenity = Math.min(100, 100 - agent.anxiety - agent.idleness);
        agent.freeEnergy = Math.max(0.4, agent.freeEnergy - 0.05);

        // Sequence pipeline gracefully
        if (this.tarlaWheat < 100) {
          agent.stage = "tohum_ekme";
          agent.targetStation = "tarla";
          this.tarlaWheat += 50.0;
        } else if (this.ambarHam < 30 && this.tarlaWheat > 10) {
          agent.stage = "toplama";
          agent.targetStation = "tarla";
          this.tarlaWheat -= 6.0;
          this.ambarHam += 6.0;
        } else if (this.degirmenWheat < 25 && this.ambarHam > 5) {
          agent.stage = "temizleme";
          agent.targetStation = "elek";
          this.ambarHam -= 5.0;
          this.degirmenWheat += 4.2;
        } else if (this.unFlour < 20 && this.degirmenWheat > 5) {
          agent.stage = "ogutme";
          agent.targetStation = "degirmen";
          this.degirmenWheat -= 5.0;
          this.unFlour += 5.0;
        } else if (this.firinBread < 15 && this.unFlour > 4) {
          agent.stage = "pisirme";
          agent.targetStation = "firin";
          this.unFlour -= 4.0;
          this.firinBread += 5.2;
        } else {
          agent.stage = "tuketim_ve_sukur";
          agent.targetStation = "sofra";
          if (this.firinBread >= 1.0) {
            this.firinBread -= 1.0;
            this.consumedBread += 1.0;
            agent.vitality = Math.min(100, agent.vitality + 3.0);
          }
        }
      }
    });

    if (this.stepCount % 5 === 0) {
      const active = activeAgents[0];
      const stageName = I18N[currentLang].stages[active.stage] || active.stage;
      this.addChronicle(
        `${active.name}: ${stageName} icra edildi. Canlılık: ${active.vitality.toFixed(0)}, Huzur: ${active.serenity.toFixed(0)}`,
        `${active.name}: Performed ${stageName}. Vitality: ${active.vitality.toFixed(0)}, Serenity: ${active.serenity.toFixed(0)}`
      );
    }

    this.updateUI();
  }

  update() {
    this.tick++;

    // Speed handling
    if (this.isPlaying && this.tick % Math.max(1, Math.floor(60 / this.speed)) === 0) {
      this.stepSimulation();
    }

    // Machine animations
    this.millAngle += 0.03 * (this.mode === "atalet" ? 0.2 : 1.2);
    this.ovenFlame = (this.ovenFlame + 0.1) % (Math.PI * 2);

    // Update particles
    for (let p of this.particles) {
      p.y += p.speedY;
      p.x += p.speedX;
      if (p.y > (this.height || 600)) {
        p.y = 0;
        p.x = Math.random() * (this.width || 800);
      }
    }
  }

  draw() {
    const ctx = this.ctx;
    const w = this.width;
    const h = this.height;

    ctx.clearRect(0, 0, w, h);

    // 1. SKY & CELESTIAL BACKGROUND (Hükümet / Sani-i Zülcelal)
    const skyGrad = ctx.createLinearGradient(0, 0, 0, h * 0.45);
    skyGrad.addColorStop(0, "#090d16");
    skyGrad.addColorStop(0.7, "#141d33");
    skyGrad.addColorStop(1, "#1f293d");
    ctx.fillStyle = skyGrad;
    ctx.fillRect(0, 0, w, h * 0.45);

    // Celestial Sun / Divine Light Source
    const sunX = w * 0.5;
    const sunY = 50;
    const sunGlow = ctx.createRadialGradient(sunX, sunY, 10, sunX, sunY, 120);
    sunGlow.addColorStop(0, "rgba(251, 191, 36, 0.95)");
    sunGlow.addColorStop(0.3, "rgba(245, 158, 11, 0.45)");
    sunGlow.addColorStop(1, "rgba(245, 158, 11, 0)");
    ctx.fillStyle = sunGlow;
    ctx.beginPath();
    ctx.arc(sunX, sunY, 120, 0, Math.PI * 2);
    ctx.fill();

    // Sun core
    ctx.fillStyle = "#fef08a";
    ctx.beginPath();
    ctx.arc(sunX, sunY, 24, 0, Math.PI * 2);
    ctx.fill();

    // Divine Title in Sky
    ctx.font = "bold 13px Cinzel, serif";
    ctx.fillStyle = "rgba(253, 224, 71, 0.85)";
    ctx.textAlign = "center";
    ctx.fillText("HÜKÜMET-İ EZELİYE (REZZÂK-I ZÜLCELÂL)", sunX, 95);
    ctx.font = "11px Inter, sans-serif";
    ctx.fillStyle = "rgba(209, 213, 219, 0.7)";
    ctx.fillText("Kozmik Giriş: Güneş Enerjisi & Rahmet Kargo Filosu", sunX, 112);

    // Draw Falling Particles (Solar Flux & Rain)
    for (let p of this.particles) {
      if (p.type === "sun") {
        ctx.fillStyle = "rgba(251, 191, 36, 0.4)";
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
        ctx.fill();
      } else {
        ctx.strokeStyle = "rgba(96, 165, 250, 0.5)";
        ctx.lineWidth = 1.5;
        ctx.beginPath();
        ctx.moveTo(p.x, p.y);
        ctx.lineTo(p.x + p.speedX * 2, p.y + p.size * 3);
        ctx.stroke();
      }
    }

    // 2. EARTH GROUND (Küre-i Arz Ofisi)
    const groundY = h * 0.45;
    const earthGrad = ctx.createLinearGradient(0, groundY, 0, h);
    earthGrad.addColorStop(0, "#1c1917");
    earthGrad.addColorStop(0.3, "#292524");
    earthGrad.addColorStop(1, "#0c0a09");
    ctx.fillStyle = earthGrad;
    ctx.fillRect(0, groundY, w, h - groundY);

    // Ground horizon contour
    ctx.strokeStyle = "#44403c";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(0, groundY);
    ctx.lineTo(w, groundY);
    ctx.stroke();

    // Stations layout along horizontal coordinates
    const stations = {
      tarla: { x: w * 0.12, y: groundY + 80, label: "1. Tarla & Tohum", icon: "🌾", val: this.tarlaWheat },
      ambar: { x: w * 0.30, y: groundY + 80, label: "2. Taşıma Ambari", icon: "📦", val: this.ambarHam },
      elek:  { x: w * 0.48, y: groundY + 80, label: "3. Temizleme Eleği", icon: "✨", val: this.degirmenWheat },
      degirmen: { x: w * 0.66, y: groundY + 80, label: "4. Yel Değirmeni", icon: "⚙️", val: this.unFlour },
      firin: { x: w * 0.84, y: groundY + 80, label: "5. Fırın & Ekmek", icon: "🔥", val: this.firinBread },
      sofra: { x: w * 0.50, y: groundY + 180, label: "6. Sofra & Şükür", icon: "🍞", val: this.consumedBread }
    };

    // Draw Stations
    // Station 1: Tarla (Wheat stalks)
    this.drawWheatField(ctx, stations.tarla.x, stations.tarla.y);
    this.drawStationCard(ctx, stations.tarla, `${this.tarlaWheat.toFixed(0)} buğday`);

    // Station 2: Ambar (Warehouse)
    this.drawWarehouse(ctx, stations.ambar.x, stations.ambar.y);
    this.drawStationCard(ctx, stations.ambar, `${this.ambarHam.toFixed(0)} ambar`);

    // Station 3: Elek (Cleaning)
    this.drawWinnowScreen(ctx, stations.elek.x, stations.elek.y);
    this.drawStationCard(ctx, stations.elek, `${this.degirmenWheat.toFixed(0)} temiz`);

    // Station 4: Yel Değirmeni (Windmill)
    this.drawWindmill(ctx, stations.degirmen.x, stations.degirmen.y);
    this.drawStationCard(ctx, stations.degirmen, `${this.unFlour.toFixed(0)} un`);

    // Station 5: Fırın (Bakery Hearth)
    this.drawOven(ctx, stations.firin.x, stations.firin.y);
    this.drawStationCard(ctx, stations.firin, `${this.firinBread.toFixed(1)} ekmek`);

    // Station 6: Sofra (Feast Table)
    this.drawFeastTable(ctx, stations.sofra.x, stations.sofra.y);
    this.drawStationCard(ctx, stations.sofra, `${this.consumedBread.toFixed(1)} şükür`);

    // Draw Flow Lines between stations
    ctx.strokeStyle = "rgba(245, 158, 11, 0.25)";
    ctx.lineWidth = 1.5;
    ctx.setLineDash([4, 4]);
    ctx.beginPath();
    ctx.moveTo(stations.tarla.x, stations.tarla.y);
    ctx.lineTo(stations.ambar.x, stations.ambar.y);
    ctx.lineTo(stations.elek.x, stations.elek.y);
    ctx.lineTo(stations.degirmen.x, stations.degirmen.y);
    ctx.lineTo(stations.firin.x, stations.firin.y);
    ctx.lineTo(stations.sofra.x, stations.sofra.y);
    ctx.stroke();
    ctx.setLineDash([]);

    // 3. DRAW AGENTS
    const activeAgents = this.mode === "compare" ? this.agents : this.agents.filter(a => a.id === this.mode);
    activeAgents.forEach((agent, idx) => {
      let targetX = stations.tarla.x;
      let targetY = stations.tarla.y;

      if (agent.targetStation && stations[agent.targetStation]) {
        targetX = stations[agent.targetStation].x;
        targetY = stations[agent.targetStation].y;
      }

      // Smooth movement towards station
      const offsetX = (idx - 1) * 25;
      agent.x += (targetX + offsetX - agent.x) * 0.08;
      agent.y += (targetY - 20 - agent.y) * 0.08;

      this.drawAgentCharacter(ctx, agent);
    });
  }

  drawStationCard(ctx, station, subtext) {
    ctx.fillStyle = "rgba(15, 23, 42, 0.85)";
    ctx.strokeStyle = "rgba(245, 158, 11, 0.3)";
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.roundRect(station.x - 55, station.y + 25, 110, 36, 6);
    ctx.fill();
    ctx.stroke();

    ctx.font = "bold 10px Inter, sans-serif";
    ctx.fillStyle = "#f3f4f6";
    ctx.textAlign = "center";
    ctx.fillText(station.label, station.x, station.y + 40);

    ctx.font = "9px Inter, sans-serif";
    ctx.fillStyle = "#fbbf24";
    ctx.fillText(subtext, station.x, station.y + 53);
  }

  drawWheatField(ctx, x, y) {
    ctx.fillStyle = "#eab308";
    for (let i = -20; i <= 20; i += 8) {
      const sway = Math.sin(this.tick * 0.05 + i) * 4;
      ctx.beginPath();
      ctx.moveTo(x + i, y + 15);
      ctx.quadraticCurveTo(x + i + sway, y - 10, x + i + sway * 1.5, y - 25);
      ctx.strokeStyle = "#ca8a04";
      ctx.lineWidth = 2.5;
      ctx.stroke();

      // Wheat ear
      ctx.fillStyle = "#facc15";
      ctx.beginPath();
      ctx.ellipse(x + i + sway * 1.5, y - 27, 4, 8, 0.2, 0, Math.PI * 2);
      ctx.fill();
    }
  }

  drawWarehouse(ctx, x, y) {
    // Barn / Silo
    ctx.fillStyle = "#78350f";
    ctx.fillRect(x - 22, y - 20, 44, 35);
    ctx.beginPath();
    ctx.moveTo(x - 26, y - 20);
    ctx.lineTo(x, y - 38);
    ctx.lineTo(x + 26, y - 20);
    ctx.closePath();
    ctx.fillStyle = "#b45309";
    ctx.fill();

    // Door
    ctx.fillStyle = "#451a03";
    ctx.fillRect(x - 8, y - 2, 16, 17);
  }

  drawWinnowScreen(ctx, x, y) {
    ctx.strokeStyle = "#94a3b8";
    ctx.lineWidth = 2;
    ctx.strokeRect(x - 18, y - 20, 36, 26);
    // mesh
    ctx.beginPath();
    for (let i = -14; i < 16; i += 6) {
      ctx.moveTo(x + i, y - 20);
      ctx.lineTo(x + i, y + 6);
    }
    ctx.strokeStyle = "rgba(203, 213, 225, 0.4)";
    ctx.stroke();
  }

  drawWindmill(ctx, x, y) {
    // Windmill base
    ctx.fillStyle = "#cbd5e1";
    ctx.beginPath();
    ctx.moveTo(x - 15, y + 15);
    ctx.lineTo(x - 8, y - 25);
    ctx.lineTo(x + 8, y - 25);
    ctx.lineTo(x + 15, y + 15);
    ctx.closePath();
    ctx.fill();

    // Blades
    ctx.save();
    ctx.translate(x, y - 25);
    ctx.rotate(this.millAngle);
    ctx.strokeStyle = "#f59e0b";
    ctx.lineWidth = 3;
    for (let i = 0; i < 4; i++) {
      ctx.rotate(Math.PI / 2);
      ctx.beginPath();
      ctx.moveTo(0, 0);
      ctx.lineTo(0, -28);
      ctx.stroke();

      ctx.fillStyle = "rgba(245, 158, 11, 0.6)";
      ctx.fillRect(-4, -26, 8, 16);
    }
    ctx.restore();
  }

  drawOven(ctx, x, y) {
    // Dome brick oven
    ctx.fillStyle = "#b91c1c";
    ctx.beginPath();
    ctx.arc(x, y - 5, 22, Math.PI, 0);
    ctx.fill();
    ctx.fillRect(x - 22, y - 5, 44, 20);

    // Fire glow
    const flameFlicker = Math.sin(this.ovenFlame) * 3;
    ctx.fillStyle = "#f97316";
    ctx.beginPath();
    ctx.arc(x, y + 2, 10 + flameFlicker, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#fef08a";
    ctx.beginPath();
    ctx.arc(x, y + 2, 5 + flameFlicker * 0.5, 0, Math.PI * 2);
    ctx.fill();
  }

  drawFeastTable(ctx, x, y) {
    // Table
    ctx.fillStyle = "#92400e";
    ctx.fillRect(x - 30, y - 5, 60, 10);
    ctx.fillRect(x - 25, y + 5, 6, 12);
    ctx.fillRect(x + 19, y + 5, 6, 12);

    // Loaf of bread on platter
    ctx.fillStyle = "#fef3c7";
    ctx.beginPath();
    ctx.ellipse(x, y - 9, 14, 5, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#d97706";
    ctx.beginPath();
    ctx.ellipse(x, y - 11, 10, 4, 0, 0, Math.PI * 2);
    ctx.fill();
  }

  drawAgentCharacter(ctx, agent) {
    const x = agent.x;
    const y = agent.y;

    // Aura / Halo based on archetype
    if (agent.id === "itidal") {
      ctx.fillStyle = "rgba(16, 185, 129, 0.2)";
      ctx.beginPath();
      ctx.arc(x, y - 8, 20, 0, Math.PI * 2);
      ctx.fill();
    } else if (agent.id === "hirs") {
      ctx.fillStyle = "rgba(239, 68, 68, 0.25)";
      ctx.beginPath();
      ctx.arc(x, y - 8, 22, 0, Math.PI * 2);
      ctx.fill();
    } else {
      // Idle grey smoke
      ctx.fillStyle = "rgba(107, 114, 128, 0.25)";
      ctx.beginPath();
      ctx.arc(x, y - 8, 16, 0, Math.PI * 2);
      ctx.fill();
    }

    // Body
    ctx.fillStyle = agent.color;
    ctx.beginPath();
    ctx.roundRect(x - 7, y - 12, 14, 20, 4);
    ctx.fill();

    // Head
    ctx.fillStyle = "#fed7aa";
    ctx.beginPath();
    ctx.arc(x, y - 18, 6, 0, Math.PI * 2);
    ctx.fill();

    // Hat / Turban
    ctx.fillStyle = agent.color;
    ctx.beginPath();
    ctx.arc(x, y - 22, 5, 0, Math.PI);
    ctx.fill();

    // Name label
    ctx.font = "bold 9px Inter, sans-serif";
    ctx.fillStyle = "#f3f4f6";
    ctx.textAlign = "center";
    ctx.fillText(agent.name.split(" ")[0], x, y - 28);
  }

  updateUI() {
    // Current active agent data
    const active = this.mode === "compare" ? this.agents[0] : (this.agents.find(a => a.id === this.mode) || this.agents[0]);

    document.getElementById("val-step").textContent = this.stepCount;
    document.getElementById("val-season").textContent = this.currentSeasonName;
    document.getElementById("val-vitality").textContent = `${active.vitality.toFixed(1)}%`;
    document.getElementById("bar-vitality").style.width = `${active.vitality}%`;

    document.getElementById("val-idleness").textContent = `${active.idleness.toFixed(1)}%`;
    document.getElementById("bar-idleness").style.width = `${active.idleness}%`;

    document.getElementById("val-joy").textContent = `${active.laborJoy.toFixed(1)}%`;
    document.getElementById("bar-joy").style.width = `${active.laborJoy}%`;

    document.getElementById("val-anxiety").textContent = `${active.anxiety.toFixed(1)}%`;
    document.getElementById("bar-anxiety").style.width = `${active.anxiety}%`;

    document.getElementById("val-serenity").textContent = `${active.serenity.toFixed(1)}%`;
    document.getElementById("bar-serenity").style.width = `${active.serenity}%`;

    // Free energy
    document.getElementById("val-free-energy").textContent = active.freeEnergy.toFixed(2);
    document.getElementById("val-stage").textContent = I18N[currentLang].stages[active.stage] || active.stage;

    // Infak & Waste UI indicators
    const elInfak = document.getElementById("val-infak");
    if (elInfak) elInfak.textContent = this.infakHavuzu.toFixed(1);
    const elIsraf = document.getElementById("val-israf");
    if (elIsraf) elIsraf.textContent = this.toplamIsraf.toFixed(1);

    // Kesb vs Halk Balance
    const totalE = Math.max(1, this.toplamHalk + this.toplamKesb);
    const halkPct = (this.toplamHalk / totalE) * 100;
    const kesbPct = (this.toplamKesb / totalE) * 100;

    document.getElementById("pct-halk").textContent = `%${halkPct.toFixed(2)}`;
    document.getElementById("pct-kesb").textContent = `%${kesbPct.toFixed(2)}`;
    document.getElementById("bar-halk").style.width = `${halkPct}%`;
    document.getElementById("bar-kesb").style.width = `${kesbPct}%`;
  }

  renderChronicleUI() {
    const listEl = document.getElementById("chronicle-list");
    if (!listEl) return;
    listEl.innerHTML = "";

    this.chronicle.slice(0, 10).forEach(item => {
      const li = document.createElement("li");
      li.className = "p-2 rounded bg-slate-900/60 border border-slate-800 text-xs text-slate-300";
      const text = currentLang === "tr" ? item.tr : item.en;
      const quoteText = currentLang === "tr" ? item.quote.tr : item.quote.en;

      li.innerHTML = `
        <div class="flex justify-between items-center text-amber-400 font-semibold mb-1">
          <span>${item.time}</span>
          <span class="text-[10px] text-slate-400 font-normal italic">${item.quote.author}</span>
        </div>
        <p class="mb-1">${text}</p>
        <p class="text-[11px] text-amber-200/80 italic border-l-2 border-amber-500/50 pl-2 mt-1">"${quoteText}"</p>
      `;
      listEl.appendChild(li);
    });
  }
}

// Global initialization
let sim;

function switchLanguage(lang) {
  currentLang = lang;
  document.querySelectorAll("[data-i18n]").forEach(el => {
    const key = el.getAttribute("data-i18n");
    if (I18N[lang][key]) {
      el.textContent = I18N[lang][key];
    }
  });
  if (sim) {
    sim.updateUI();
    sim.renderChronicleUI();
  }
}

window.addEventListener("DOMContentLoaded", () => {
  sim = new KureCanvasSimulation("simCanvas");

  // Controls listeners
  document.getElementById("btn-play-pause").addEventListener("click", () => {
    sim.isPlaying = !sim.isPlaying;
    document.getElementById("btn-play-pause").textContent = sim.isPlaying 
      ? I18N[currentLang].pause 
      : I18N[currentLang].play;
  });

  document.getElementById("btn-step").addEventListener("click", () => {
    sim.isPlaying = false;
    document.getElementById("btn-play-pause").textContent = I18N[currentLang].play;
    sim.stepSimulation();
  });

  document.getElementById("btn-reset").addEventListener("click", () => {
    sim.reset();
  });

  document.getElementById("select-strategy").addEventListener("change", (e) => {
    sim.setMode(e.target.value);
  });

  document.getElementById("slider-speed").addEventListener("input", (e) => {
    sim.speed = parseFloat(e.target.value);
    document.getElementById("val-speed").textContent = `${sim.speed}x`;
  });

  document.getElementById("btn-lang-tr").addEventListener("click", () => switchLanguage("tr"));
  document.getElementById("btn-lang-en").addEventListener("click", () => switchLanguage("en"));

  // Animation Loop
  function loop() {
    sim.update();
    sim.draw();
    requestAnimationFrame(loop);
  }
  requestAnimationFrame(loop);
});
