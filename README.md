# CineAgent Studio: Multi-Agent Network for Film Pre-Production & Virtual Backlot

![Agentic Cinema](https://img.shields.io/badge/Agentic%20Cinema-Hackathon%20Project-cyan?style=for-the-badge)
![Gemini AI](https://img.shields.io/badge/Google-Gemini%20API-blue?style=for-the-badge)
![MCP](https://img.shields.io/badge/Model%20Context-Protocol%20(MCP)-magenta?style=for-the-badge)

**CineAgent Studio** is a production-ready AI multi-agent workspace built for the **Agentic Cinema Hackathon**. It automates film pre-production workflows, screenplay scene breakdowns, visual storyboarding, voice table-reads, and studio call sheet logistics.

---

## 🎬 Key Features & Multi-Agent Network

1. 📜 **Script Breakdown Agent**: Ingests screenplay text and extracts structured scene schemas (locations, time of day, characters, props, lighting/VFX, emotional beats).
2. 🎥 **Storyboard & Visual VFX Agent**: Generates cinematographic camera shot panels (Wide, Medium, Close-up, Tracking) with prime lens recommendations, Imagen 3 visual prompts, and visual panel renders.
3. 🎙️ **Voice Table-Read Agent**: Assigns distinct voice personas (pitch, rate, style) and generates multi-speaker dialogue tracks for cast table-reads using Web Audio API synthesis.
4. 📋 **Production Logistics Agent**: Computes Day 1 studio call sheets, camera shot lists, crew requirements, and estimated shooting budgets ($38,000 USD).
5. 🔌 **Model Context Protocol (MCP) Bridge**: Integrates partner tools required by the hackathon challenge (ClickHouse SQL logs, Grafana performance telemetry, and Replit cloud rendering hooks).

---

## 🚀 Quick Start Guide

### 1. Prerequisites & Installation
```bash
# Install Python dependencies
pip install -r requirements.txt
```

### 2. Launch Local Server
```bash
# Start FastAPI backend server
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

### 3. Open Web Dashboard
Open **`http://127.0.0.1:8000`** in your web browser.

---

## 🧪 License & Hackathon Attribution
Built for the **Agentic Cinema Hackathon** powered by **Google Cloud Agent Builder**, **Gemini**, and **Model Context Protocol (MCP)**.
