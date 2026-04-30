# Distributed UAV Command & Control (C2) System (V1)

**Version 1.0 - MVP Release**

> **UPDATE / ATTENTION:** This repository is the foundational (Phase 1) version of the project. A more comprehensive Phase 2 version, developed using PyTorch and OpenCV (with details available in my CV), can be found here: [UAV-C2-V2-Sentient-AI](https://github.com/furkanonur-ds-space/UAV-C2-V2-Sentient-AI)

This project is a **Hardware-in-the-Loop (HITL)** simulation designed to replicate a real-world drone operation environment. It establishes a low-latency communication backbone between a **Ground Control Station (GCS)**, an **Autonomous UAV**, and an **Electronic Warfare (Jammer)** unit using distributed nodes over a local network.

## Key Features

* **Real-Time Telemetry & Video:** Full-duplex communication using **WebSockets** (Socket.IO).
* **Distributed Architecture:**
    * **Node 1 (GCS):** Desktop-based Retro Pixel Dashboard.
    * **Node 2 (UAV):** Mobile-based agent with Pixel Art visual feedback.
    * **Node 3 (Jammer):** Electronic Warfare unit capable of signal jamming simulation.
* **Electronic Warfare:** Simulates signal noise and packet loss via a "Jammer" switch.
* **Secure Tunneling:** Compatible with **Ngrok** for external access.

## Screenshots

### Ground Control Station (GCS)
<img src="screenshots/gcs.png" width="600" alt="GCS Interface">

### UAV Agent (Drone View)
<img src="screenshots/drone.jpeg" width="300" alt="Drone Interface">

## Installation

1. Clone the repository.
2. Create a virtual environment: `python -m venv .venv`
3. Install dependencies: `pip install -r requirements.txt`
4. Run the server: `python app.py`

## Roadmap

* **V1 (Current):** Basic Telemetry, Video Streaming, Hardcoded Jamming.
* **V2 (Upcoming):** AI-based Signal Reconstruction using PyTorch to fix jammed signals.
* **V3 (Future):** "Genesis" Swarm Intelligence integration for autonomous pathfinding.
