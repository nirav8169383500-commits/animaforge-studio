# AnimaForge Studio

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-green.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/python-3.10%2B-blue.svg" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/node-20%2B-green.svg" alt="Node 20+">
  <img src="https://img.shields.io/badge/remotion-4.0-orange.svg" alt="Remotion 4.0">
  <img src="https://img.shields.io/badge/faster--whisper-CPU%20int8-ff69b4.svg" alt="Faster-Whisper CPU int8">
  <img src="https://img.shields.io/badge/edge--tts-neural-9cf.svg" alt="Edge-TTS Neural">
  <img src="https://img.shields.io/badge/youtube%20api-v3-red.svg" alt="YouTube Data API v3">
  <img src="https://img.shields.io/badge/platform-windows%20%7C%20linux-lightgrey.svg" alt="Windows | Linux">
  <img src="https://img.shields.io/badge/cost-zero%20cost-brightgreen.svg" alt="Zero Cost">
  <img src="https://img.shields.io/badge/gpu-not%20required-important.svg" alt="No GPU Required">
</p>

> **Zero-cost, CPU-only automated 2D+3D YouTube Shorts & Reels animation studio** powered by Remotion, Faster-Whisper, and YouTube Data API v3.

---

## 🎯 Architecture: 80% Pro-2D + 20% Lightweight-3D (CPU-Only Pipeline)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         ANIMAFORGE STUDIO PIPELINE                          │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌──────────────┐     ┌──────────────────┐     ┌────────────────────┐    │
│   │ Topic Finder │────▶│ Voice & Captions │────▶│   Remotion Render  │    │
│   │  (DDG Search)│     │  (Edge-TTS +     │     │  (80% 2D / 20% 3D) │    │
│   │  + History   │     │  Faster-Whisper) │     │  CPU int8 + Angle  │    │
│   └──────────────┘     └──────────────────┘     └─────────┬──────────┘    │
│                                                          │               │
│                                                          ▼               │
│                                              ┌────────────────────────┐   │
│                                              │   YouTube Uploader     │   │
│                                              │   (OAuth + Resumable)  │   │
│                                              └────────────────────────┘   │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│  2D LAYER (80%)                          │  3D LAYER (20%)                  │
│  ────────────────────────────────────────┼────────────────────────────────  │
│  • Dynamic word-level captions           │  • @react-three/fiber canvas     │
│  • Animated title with opacity easing    │  • Rotating cube mesh            │
│  • Glassmorphism caption box             │  • Ambient + point lighting      │
│  • Gradient background + b-roll overlay  │  • CPU software rasterization    │
│  • 1080×1920 @ 30fps vertical format     │  • Angle (SwiftShader) backend   │
│  • No GPU — runs on Ryzen 5 5600GT       │  • Zero WebGPU/Metal/Vulkan deps │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## ✨ Features

| Category | Features |
|----------|----------|
| **🎬 Video Generation** | Remotion 4.x with React + TypeScript, vertical 1080×1920 @ 30fps |
| **🎙️ Voice & Captions** | Edge-TTS neural voices + Faster-Whisper CPU int8 word-level timestamps |
| **🎨 2D/3D Hybrid** | 80% polished 2D UI (glassmorphism, gradients, animations) + 20% lightweight Three.js 3D |
| **🔍 Topic Discovery** | DuckDuckGo trending search + local history deduplication |
| **📤 YouTube Upload** | OAuth2 resumable upload, #Shorts tags, category auto-selection |
| **⏰ Automation** | Windows Task Scheduler daily 9 AM pipeline (`setup_scheduler.ps1`) |
| **💰 Zero Cost** | No GPU, no cloud credits, no paid APIs — runs entirely on CPU |
| **🪶 Lightweight** | ~200MB deps, renders in <2 min on Ryzen 5 5600GT |

---

## 🚀 Quick Start

### Prerequisites
- **Node.js 20+** & **npm**
- **Python 3.10+** & **pip**
- **FFmpeg** (for Remotion rendering)
- **Windows 10/11** (for Task Scheduler) or Linux/macOS (cron)

### 1. Clone & Install
```bash
git clone https://github.com/nirav8169383500-commits/animaforge-studio.git
cd animaforge-studio

# Python deps (Faster-Whisper, Edge-TTS, Google Auth, DDG)
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate # Linux/macOS
pip install -r requirements.txt

# Node deps (Remotion, Three.js, React)
cd remotion-studio
npm install
cd ..
```

### 2. Configure Environment
```bash
copy .env.example .env     # Windows
# cp .env.example .env     # Linux/macOS

# Edit .env with your values:
# - Add YouTube client_secrets.json to scripts/ (from Google Cloud Console)
# - Adjust WHISPER_MODEL_SIZE if needed (tiny=fastest, base=balanced)
```

### 3. Test Pipeline
```bash
# Run full pipeline once
venv\Scripts\python scripts\autopilot.py

# Or test components individually:
venv\Scripts\python scripts\topic_finder.py
venv\Scripts\python scripts\voice_and_captions.py "Your test topic"
cd remotion-studio && npx remotion render ShortsComposition ../output/test.mp4
```

### 4. Enable Daily Automation (Windows)
```powershell
# Run as Administrator
PowerShell -ExecutionPolicy Bypass -File scripts\setup_scheduler.ps1
```

### 5. YouTube OAuth Setup
1. Go to [Google Cloud Console](https://console.cloud.google.com/apis/credentials)
2. Create OAuth 2.0 Client ID (Desktop App)
3. Download `client_secrets.json` → place in `scripts/`
4. First run opens browser for consent; token cached to `scripts/token.json`

---

## 📁 Project Structure

```
animaforge-studio/
├── .env.example              # Environment template
├── .gitignore                # Ignores venv, node_modules, outputs, secrets
├── LICENSE                   # MIT License
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── assets/
│   ├── backgrounds/          # Background images/videos (.gitkeep)
│   └── memes/                # Meme assets (.gitkeep)
├── output/                   # Rendered videos, audio, captions (.gitkeep)
│   ├── short_output.mp4      # Final Short
│   ├── narration.mp3         # Edge-TTS audio
│   └── captions.json         # Word timestamps from Whisper
├── remotion-studio/          # Remotion 4.x project
│   ├── package.json
│   ├── tsconfig.json
│   ├── remotion.config.ts    # Concurrency=1, Angle renderer
│   └── src/
│       ├── index.ts          # Root registration
│       ├── Root.tsx          # Composition definition
│       └── ShortsComposition.tsx  # 80% 2D + 20% 3D component
├── scripts/
│   ├── autopilot.py          # Main orchestration pipeline
│   ├── topic_finder.py       # DDG trending + history
│   ├── voice_and_captions.py # Edge-TTS + Faster-Whisper
│   ├── youtube_uploader.py   # OAuth2 resumable upload
│   └── setup_scheduler.ps1   # Windows Task Scheduler registration
└── venv/                     # Python virtual environment (ignored)
```

---

## ⚙️ Configuration Highlights

| File | Purpose |
|------|---------|
| `remotion.config.ts` | `Config.setConcurrency(1)`, `Angle` GL renderer for CPU |
| `.env.example` | All tunable params (model, voice, resolution, schedule) |
| `scripts/autopilot.py` | Pipeline order: Topic → Voice → Render → Upload |
| `package.json` | Remotion 4, React 19, Three.js, @react-three/fiber |

---

## 🔧 Troubleshooting

| Issue | Fix |
|-------|-----|
| `npx remotion render` fails | Ensure FFmpeg in PATH; check `remotion.config.ts` concurrency=1 |
| Whisper model download slow | First run downloads ~150MB; subsequent runs use cache |
| YouTube upload 403 | Verify OAuth scope `youtube.upload`; re-auth delete `token.json` |
| 3D canvas black/blank | Angle renderer needs `Config.setChromiumOpenGlRenderer('angle')` |
| Windows scheduler doesn't run | Run `setup_scheduler.ps1` as Administrator; check Task Scheduler history |

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgments

- [Remotion](https://remotion.dev/) — Programmatic video generation
- [Faster-Whisper](https://github.com/SYSTRAN/faster-whisper) — CPU-optimized ASR
- [Edge-TTS](https://github.com/rany2/edge-tts) — Microsoft neural voices
- [@react-three/fiber](https://docs.pmnd.rs/react-three-fiber) — React renderer for Three.js
- [YouTube Data API v3](https://developers.google.com/youtube/v3) — Video upload