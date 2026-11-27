# AgriAI Challenge Arena — Human vs AI Interactive Competition Platform

> **Tagline:** *One Problem. Two Minds. The Audience Decides.*  
> **Subtitle:** *Powered by AgriAI Pro — Autonomous Agronomic OS & Smart Village Intelligence Ecosystem.*

Designed to operate alongside **AgriAI Pro** at science exhibitions, conferences, and innovation showcases. Visitors compete against AgriAI Pro by solving randomly selected real-world crises in agriculture, water management, soil health, renewable energy, and smart villages. The audience anonymously judges both solutions, culminating in a dramatic unmasking and referee debrief!

---

## 🌟 Key Exhibition Highlights

1. **Dual-Mind Arena Format:** Real-time confrontation between human grassroots intuition and AgriAI Pro's deep agronomic reasoning.
2. **10 Challenge Categories:**
   - 🌾 Smart Agriculture
   - 🌱 Soil Health
   - 💧 Water Management
   - ⚡ Renewable Energy
   - 🧪 Hydroponics
   - ♻️ Agricultural Waste Management
   - 🏡 Smart Village Management
   - 🔄 Sustainability
   - 🛡️ Environmental Protection
   - 🔮 Advanced Mystery Challenges
3. **Blind Anonymous Voting:** Solutions are randomized as **Solution Alpha** vs **Solution Beta**, strictly concealing authorship to ensure zero bias from the crowd.
4. **Multi-Device Audience Engagement:** Attendees scan a QR code with their mobile phones to cast live votes and tap floating sentiment reactions (👏, 🌱, 💡, ⚡, 🏆).
5. **Projector / Stage Display Mode (`/projector.html`):** Ultra-high contrast, large-format UI designed for overhead booth monitors and stage screens.
6. **Zero-Downtime Hybrid AI Engine:**
   - **Online:** Powered by Google Gemini API (`gemini-2.5-flash`).
   - **Offline / Local Exhibition Core:** Built-in Autonomous Agronomic Neural Synthesizer ensuring instant, bulletproof performance without internet.
7. **Procedural Web Audio & Speech Synthesizer:** 100% offline procedural audio chimes, countdown ticks, fanfares, and Text-to-Speech voice announcements.
8. **High-Resolution Canvas Certificate Generator:** Instantly renders and downloads official exhibition certificates with SHA256 authentication seals.

---

## 🚀 Quick Start Guide

### 1. Launch the Server
From the project folder:
```bash
# Windows One-Click
start_arena.bat

# Or using Python 3
python server\server.py 3001
```

### 2. Access the Application Views
- **Challenger Kiosk Terminal:** [http://localhost:3001](http://localhost:3001)
- **Overhead Stage / Projector Screen:** [http://localhost:3001/projector.html](http://localhost:3001/projector.html)
- **Audience Mobile Voting:** `http://<YOUR-LAN-IP>:3001/audience.html` (Accessible via on-screen QR Code)

---

## 🔄 Core Competition Workflow

```
[ Step 1: Start Challenge ]
         │
         ▼
[ Step 2: Random Challenge Roulette ] ── (Operator Manual Override available)
         │
         ▼
[ Step 3: Human Rapid Solution Editor ] ── (60s / 90s / 120s Countdown Timer)
         │
         ▼
[ Step 4: AgriAI Pro Autonomous Synthesis ]
         │
         ▼
[ Step 5: Anonymous Blind Voting ] ── (Audience QR Mobile Voting + Reactions)
         │
         ▼
[ Step 6: Dramatic Reveal & Debrief ] ── (Unmasking, Radar Scores, Winner Banner)
         │
         ▼
[ Step 7: Hall of Fame & Certificates ] ── (Export PNG / Print)
```

---

## 📂 Project Architecture

```
AgriAI-Challenge-Arena/
├── server/
│   ├── server.py              # Zero-dependency HTTP/REST server & voting sync
│   ├── challenges_db.py       # 22+ deep challenges across 10 categories
│   ├── agronomic_ai.py        # Gemini API client + Autonomous Neural fallback
│   └── data/
│       └── matches.json       # Match persistence & Hall of Fame records
├── public/
│   ├── index.html             # Challenger Kiosk & Main Arena Interface
│   ├── audience.html          # Mobile-optimized Audience Voting App
│   ├── projector.html         # Large-Format Stage Display View
│   ├── css/
│   │   ├── arena.css          # Theme variables & base layout
│   │   ├── components.css     # Buttons, timers, meters, cards
│   │   └── animations.css     # Roulette spin, pulse, confetti, reveal
│   ├── js/
│   │   ├── arena-app.js       # Main state machine (Steps 1-7)
│   │   ├── audio-sfx.js       # Procedural Web Audio API sound generator
│   │   ├── certificate.js     # HTML5 Canvas 1600x1000 certificate creator
│   │   └── audience-client.js # Smartphone voting client
│   └── assets/
│       └── logo.svg           # Vector brand emblem
├── .env                       # Server configuration & Gemini API key
├── start_arena.bat            # Windows startup script
├── test_arena.py              # Automated verification test suite
└── README.md                  # Comprehensive platform documentation
```

---

## ⚙️ Environment Configuration (`.env`)

```ini
PORT=3001
HOST=0.0.0.0
GEMINI_API_KEY=YOUR_GEMINI_API_KEY_HERE
GEMINI_MODEL=gemini-2.5-flash
APP_ENV=production
```

---

## 🧪 Automated Testing
Run the test suite anytime:
```bash
python test_arena.py
```
Validates the challenge database, offline AI engine, state transitions, voting anonymity, persistence, and all client assets.
