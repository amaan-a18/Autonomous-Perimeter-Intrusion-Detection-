<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f0c29,50:302b63,100:ff0040&height=240&section=header&text=PERIMETER%20SENTINEL&fontSize=60&fontColor=ffffff&animation=twinkling&fontAlignY=38&desc=Autonomous%20Perimeter%20Intrusion%20Detection&descAlignY=58&descSize=20" width="100%"/>

<a href="https://github.com/amaan-a18/Autonomous-Perimeter-Intrusion-Detection-">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=2800&pause=700&color=FF0040&center=true&vCenter=true&width=700&lines=Sensors+that+never+sleep.;Edge+firmware+%E2%86%92+MQTT+%E2%86%92+Machine+Learning.;Real-time+threat+classification.;Intruders+detected.+Alarms+raised.+Autonomously." alt="Typing SVG" />
</a>

<br/>

![Status](https://img.shields.io/badge/STATUS-ACTIVE-00ff9d?style=for-the-badge&labelColor=0f0c29)
![IoT](https://img.shields.io/badge/IoT-EDGE%20FIRMWARE-ff0040?style=for-the-badge&labelColor=0f0c29)
![MQTT](https://img.shields.io/badge/MQTT-MOSQUITTO-660066?style=for-the-badge&logo=eclipsemosquitto&logoColor=white&labelColor=0f0c29)
![ML](https://img.shields.io/badge/ML-THREAT%20CLASSIFIER-ffaa00?style=for-the-badge&logo=scikitlearn&logoColor=white&labelColor=0f0c29)
![Dashboard](https://img.shields.io/badge/LIVE-DASHBOARD-00b4ff?style=for-the-badge&labelColor=0f0c29)
![Course](https://img.shields.io/badge/CSE7102-MINI%20PROJECT-8a2be2?style=for-the-badge&labelColor=0f0c29)

**[🎥 Demo](#-demo) · [🧠 How It Works](#-how-it-works) · [🚀 Quick Start](#-quick-start) · [🗂 Structure](#-repository-map) · [📄 Docs](#-papers--docs)**

</div>

---

## 🛰️ What Is This?

> **A fully autonomous perimeter-security pipeline.** Edge sensors watch the boundary, stream telemetry over MQTT, a machine-learning model decides *"harmless or hostile?"* in real time, and a live dashboard lights up the moment something crosses the line. **No human in the loop.**

Traditional perimeter security = guards staring at screens + dumb motion sensors that scream at every cat, leaf, and gust of wind. This project replaces that with **sensing → streaming → learning → alerting**, end to end.

```
                    ╔═══════════════════════════════════════╗
                    ║     ·  ·  ·  ·  ·  ·  ·  ·  ·  ·     ║
                    ║   ·    ┌─────────────────────┐    ·  ║
                    ║  ·     │   ·   PROTECTED  ·  │     · ║
                    ║  ·     │      ZONE   ◉       │     · ║
                    ║  ·     │   ·               · │     · ║
                    ║   ·    └─────────────────────┘    ·  ║
                    ║     ·  ·  ·  ·  ·  ·  ·  ·  ·  ·     ║
                    ╚═══════════════════════════════════════╝
                         📡 sensor    📡 sensor    📡 sensor
                              \          |          /
                               \         |         /
                                ▼        ▼        ▼
                          ═══════ MQTT  BROKER ═══════
                                         │
                                         ▼
                                🧠  ML  CLASSIFIER
                                         │
                                         ▼
                                🚨  LIVE  DASHBOARD
```

---

## ⚡ Feature Highlights

<table>
<tr>
<td width="50%">

### 📡 Edge Sensing
Embedded **firmware** reads perimeter sensors and publishes readings continuously — lightweight, low-latency, always on.

</td>
<td width="50%">

### 🔌 MQTT Backbone
A **Mosquitto** broker moves telemetry with a tiny footprint. Publish/subscribe keeps every component decoupled.

</td>
</tr>
<tr>
<td width="50%">

### 🧠 ML Threat Detection
A trained **machine-learning model** separates real intrusions from environmental noise — fewer false alarms, faster response.

</td>
<td width="50%">

### 🖥️ Live Dashboard
A real-time **web dashboard** surfaces alerts, sensor health and event history the instant they happen.

</td>
</tr>
</table>








---

## 🎥 Demo

> A full walkthrough lives in the [`Demo Video/`](./Demo%20Video) folder.



</div>

---

## 🧰 Tech Stack

| Layer | Folder | Role |
|:--|:--|:--|
| 🔩 **Edge** | [`firmware/`](./firmware) | Sensor-node code that captures and publishes readings |
| 🔌 **Messaging** | [`mosquitto/`](./mosquitto) | MQTT broker configuration |
| ⚙️ **Server** | [`backend/`](./backend) | Subscribes to telemetry, runs inference, serves events |
| 🧠 **Intelligence** | [`ml/`](./ml) | Model training, evaluation and exported classifier |
| 🗃️ **Data** | [`dataset/`](./dataset) | Sensor data used to train and test the model |
| 🖥️ **Frontend** | [`dashboard/`](./dashboard) | Live monitoring interface |

<!-- EDIT: add exact languages/frameworks, e.g. Python · FastAPI · scikit-learn · ESP32 · React -->

---

## 🚀 Quick Start

> 📘 The complete, step-by-step instructions are in **[`RUN_GUIDE.md`](./RUN_GUIDE.md)**. Here's the bird's-eye view:

```bash
# 1️⃣  Clone the repo
git clone https://github.com/amaan-a18/Autonomous-Perimeter-Intrusion-Detection-.git
cd Autonomous-Perimeter-Intrusion-Detection-

# 2️⃣  Start the MQTT broker
#     (config lives in /mosquitto)

# 3️⃣  Launch the backend
#     (see /backend)

# 4️⃣  Open the dashboard
#     (see /dashboard)

# 5️⃣  Flash the firmware onto your sensor node
#     (see /firmware)
```

```
   ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐
   │ BROKER  │ ─▶ │ BACKEND │ ─▶ │DASHBOARD│ ─▶ │FIRMWARE │
   │    1    │    │    2    │    │    3    │    │    4    │
   └─────────┘    └─────────┘    └─────────┘    └─────────┘
        ▲ start in this order, then flash the sensor node ▲
```

---

## 🗂 Repository Map

```
📦 Autonomous-Perimeter-Intrusion-Detection-
 ┣ 🎥 Demo Video/        → recorded system walkthrough
 ┣ ⚙️  backend/           → server, MQTT subscriber, inference
 ┣ 🖥️  dashboard/         → real-time monitoring UI
 ┣ 🗃️  dataset/           → training & test data
 ┣ 🔩 firmware/          → edge sensor code
 ┣ 🧠 ml/                → model training & evaluation
 ┣ 🔌 mosquitto/         → MQTT broker config
 ┣ 📊 FINAL REVIEW MINI PROJECT CSE7102 PPT.pptx
 ┣ 📝 IEEE_16.docx       → IEEE-format paper
 ┣ 📘 RUN_GUIDE.md       → how to run everything
 ┗ 📕 reportf[TL].pdf    → full project report
```

---

## 📄 Papers & Docs

| 📎 Document | What's inside |
|:--|:--|
| [`reportf[TL].pdf`](./reportf%5BTL%5D.pdf) | Full project report |
| [`IEEE_16.docx`](./IEEE_16.docx) | IEEE-style research paper |
| [`FINAL REVIEW MINI PROJECT CSE7102 PPT.pptx`](./FINAL%20REVIEW%20MINI%20PROJECT%20CSE7102%20PPT.pptx) | Final-review presentation |
| [`RUN_GUIDE.md`](./RUN_GUIDE.md) | Setup & run instructions |

---



## 🛣️ Roadmap

- [x] Edge firmware + sensor streaming
- [x] MQTT-based transport
- [x] ML threat classifier
- [x] Real-time dashboard
- [ ] 📱 Mobile push / SMS alerts
- [ ] 📷 Camera + vision fusion
- [ ] 🗺️ Multi-zone heat-map view
- [ ] ☁️ Cloud deployment & long-term analytics
- [ ] 🔐 TLS + authenticated MQTT

---

## 🤝 Contributing

Ideas, issues and PRs are welcome. Fork → branch → commit → pull request. 🚀

---

<div align="center">

### 👨‍💻 Built by [**@amaan-a18**](https://github.com/amaan-a18)

*CSE7102 Mini Project*

⭐ **If this project impressed you, drop a star!** ⭐

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:ff0040,50:302b63,100:0f0c29&height=140&section=footer" width="100%"/>

</div>
