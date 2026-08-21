# Africa Offline AI Studio (LocalLLMStudio)
> **Author:** Habib Aliyu Yunus  
> **Challenge:** Africa Deep Tech Laptop LLM Challenge 2026  

---

## 🚀 Overview
**Africa Offline AI Studio** is a robust, production-grade, offline-first artificial intelligence workspace designed to operate seamlessly on standard laptop hardware without internet dependencies. Built specifically to tackle computational and infrastructural constraints across Africa, the platform delivers intelligent code assistance, localized academic support (JAMB, WAEC, NECO), structured subject engines, and real-time document interaction entirely locally via Ollama.

---

## 🛠️ Key Architectural Features

* **100% Offline Execution:** Runs completely locally leveraging lightweight open-source models (such as `llama3.2:1b`) powered by Ollama.
* **Centralized DTO Contract (`AIRequest`):** Standardizes data transfer, safe default handling, input sanitization, type safety, and seamless serialization across system detectors, routers, and subject engines.
* **Hardware-Optimized Reliability:** Features dynamic runtime timeout configurations (extended up to 300 seconds) and keep-alive RAM caching (`10m`) to eliminate cold-start loading dropouts and inference timeouts on standard laptops.
* **Intelligent Modular Pipeline:** Includes dedicated routing schemas, document chunking algorithms, FAISS vector search integration, and custom prompt formatting.

---

## 📂 Project Structure

```text
Laptop-LLM-Project/
├── backend/
│   ├── core/
│   │   ├── request.py         # Standardized AI Request DTO & Normalization
│   │   ├── router.py          # Intent & Subject Routing Engine
│   │   └── orchestrator.py    # Pipeline Execution Coordinator
│   ├── llm/
│   │   └── ollama_connector.py # Resilient Ollama HTTP client with keep-alive & timeout handling
│   └── services/              # Document, chat, and history processing services
├── frontend/                  # Responsive web interface controllers & static assets
└── README.md