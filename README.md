<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img alt="Othmane Moussawi — AI and Data engineering student. Builds RAG, multi-agent systems, data platforms and speech models. Seeking a 4 to 6 month PFE internship from February 2027." src="assets/header-dark.svg" width="100%">
</picture>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Othmane%20Moussawi-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/othmanemoussawi/)
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-OthmaneW-FFD21E?style=flat-square&logo=huggingface&logoColor=black)](https://huggingface.co/OthmaneW)
[![Play](https://img.shields.io/badge/▶%20Play-Le%20Gardien%20du%20Brouillard-8250df?style=flat-square)](https://othmanew37.github.io/LeGardienDuBrouillard/)

</div>

---

## 🗣️ Speech AI

| Project | What it does | Stack |
|---|---|---|
| [**Tachelhit ASR** ⵜⴰⵛⵍⵃⵉⵜ](https://github.com/OthmaneW37/tachelhit-asr) | Speech translation and transcription for **Tachelhit**, the Amazigh language of the Souss, spoken by millions but rarely written. Whisper fine-tuning, and the goal of a first open transcription test set. 🚧 *work in progress* | Whisper · PyTorch · HF Transformers · AMD ROCm |
| [**Vocalis**](https://github.com/OthmaneW37/Vocalis) | Offline push-to-talk dictation for Windows. Two engines: Whisper, and a **Conformer + CTC written and trained from scratch** (BPE tokenizer, log-Mel features, SpecAugment). | PyTorch · faster-whisper · Gradio |

<details>
<summary><b>Architecture — Tachelhit ASR</b></summary>

```mermaid
flowchart LR
  A[Tachelhit audio<br/>films + crowdsourced] --> B[16 kHz decoding<br/>Souss accent filter]
  B --> C[Whisper fine-tuning<br/>single AMD GPU · ROCm]
  C --> D[Phase A<br/>speech → Arabic text]
  C --> E[Phase B<br/>speech → Latin / Tifinagh]
  D & E --> F[WER · CER · chrF]
```
</details>

## 🧠 Agents, RAG & LLM infrastructure

| Project | What it does | Stack |
|---|---|---|
| [**AI Gateway**](https://github.com/OthmaneW37/AI-Gateway) | One API in front of several LLM providers: routing, retries, fallbacks, structured output and streaming. | FastAPI · HTTPX · Pydantic · SSE · Pytest · Docker |
| [**WAC Sport Analytics**](https://github.com/OthmaneW37/multi-agent-rag) | Multi-agent RAG for football tactics: Scout, Modeler, Tactician and Validator agents. | LangChain · LlamaIndex · ChromaDB · FastAPI |
| [**Literary Knowledge Graph**](https://github.com/OthmaneW37/Literary-Knowledge-Graph) | Local assistant for novels: BM25 + graph retrieval, answers with verifiable citations. | Ollama · Neo4j · BM25 |

<details>
<summary><b>Architecture — AI Gateway & WAC Sport Analytics</b></summary>

```mermaid
flowchart LR
  C[Client] --> G[FastAPI gateway]
  G --> R{Router}
  R --> P1[Provider A]
  R -. retry / fallback .-> P2[Provider B]
  R -. fallback .-> P3[Provider C]
  P1 & P2 & P3 --> S[Structured output<br/>or SSE stream] --> C
```

```mermaid
flowchart LR
  Q[Tactical question] --> S[Scout]
  S --> M[Modeler]
  M --> T[Tactician]
  T --> V[Validator]
  V --> A[Grounded answer]
  DB[(ChromaDB<br/>FootyStats data)] -.-> S
```
</details>

## 🏗️ Data platforms

| Project | What it does | Stack |
|---|---|---|
| [**BlueBuzz**](https://github.com/OthmaneW37/BlueBuzz) | Predicts from a post's first 10 minutes of engagement whether it will be in the top 1 % one hour later. Kappa + medallion lakehouse on the live Bluesky firehose. Team of three: I own ingestion, Bronze/Silver, data quality, pseudonymisation and replay. | Kafka · Spark · Delta Lake · Great Expectations · MLflow · Docker |
| [**AnalyticsNews**](https://github.com/OthmaneW37/AnalyticsNews) | Multilingual news data platform: streaming, orchestration, NLP enrichment and an analytics dashboard. | Kafka · Airflow · MinIO · DuckDB · BERTopic · FastAPI · Kubernetes · Next.js |

<details>
<summary><b>Architecture — BlueBuzz</b></summary>

```mermaid
flowchart LR
  J[Bluesky Jetstream] --> K[(Kafka<br/>single log)]
  K --> B[Bronze<br/>raw events]
  B --> S[Silver<br/>quality checks · pseudonymised]
  S --> G[Gold<br/>features · Spark SQL cube]
  G --> ML[MLlib + MLflow<br/>virality at H+1]
  K -. Kappa replay .-> B
```
</details>

## 🎮 Neuroevolution

| Project | What it does | Stack |
|---|---|---|
| [**Le Gardien du Brouillard**](https://github.com/OthmaneW37/LeGardienDuBrouillard) · [▶ play](https://othmanew37.github.io/LeGardienDuBrouillard/) | Souls-like boss fight where the boss is **not scripted**: a neural network trained by a genetic algorithm picks its moves, and Reynolds steering behaviours carry them out. Includes a five-ghoul pack sharing one network that learned to surround the player. | JavaScript · p5.js · neural nets · genetic algorithms |

<details>
<summary><b>How the boss thinks</b></summary>

```mermaid
flowchart LR
  P[What the boss perceives<br/>distance · player state · obstacles] --> N[Neural network<br/>weights evolved by selection]
  N --> W[Decision]
  W --> B[seek · arrive · flee · evade<br/>pursue · wander · avoid]
  B --> A[Boss movement & attacks]
  A -. fitness in training fights .-> E[Genetic algorithm] -.-> N
```
</details>

## 🔍 Applied ML

- [**FraudIA**](https://github.com/OthmaneW37/FraudIA) — fraud detection with imbalanced learning, SHAP explanations and human-in-the-loop review. *XGBoost · SHAP · SMOTE*
- [**sentiment-app**](https://github.com/OthmaneW37/sentiment-app) — French customer-review classifier shipped as a CLI, an API with an abstention threshold, a Streamlit UI and a pip package. *scikit-learn · FastAPI · Streamlit*

<details>
<summary><b>More projects</b></summary>

- [**Knowledge Graph RAG**](https://github.com/OthmaneW37/knowledge-graph-rag) — hybrid graph + vector retrieval for grounded LLM answers.
- [**LucidSelect**](https://github.com/OthmaneW37/LucidSelect) — Chrome extension: ask an LLM about the text you select on a page.
- [**Moments**](https://github.com/OthmaneW37/Moments) — full-stack social memory app, FastAPI + React, PWA and image analysis.
- [**BuyClothesFlutterApp**](https://github.com/OthmaneW37/BuyClothesFlutterApp) — Flutter + Firestore shop where Gemini detects a garment's category from its photo.
</details>

---

## 🛠️ Now shipping

<!--NOW:START-->
| Repo | Last commit | When |
|---|---|---|
| [**Literary-Knowledge-Graph**](https://github.com/OthmaneW37/Literary-Knowledge-Graph) | feat: editorial reports for publishers and an optional hosted model | today |
| [**BlueBuzz**](https://github.com/OthmaneW37/BlueBuzz) | docs(handoff): passation du volet 2 écrite comme des consignes direct… | today |
| [**BuyClothesFlutterApp**](https://github.com/OthmaneW37/BuyClothesFlutterApp) | Rendu : captures d'ecran, images de test de l'IA et auteur dans le RE… | 3 days ago |
| [**Vocalis**](https://github.com/OthmaneW37/Vocalis) | feat(direct): lire un apercu audio borne sans interrompre la capture | 5 days ago |
| [**sentiment-app**](https://github.com/OthmaneW37/sentiment-app) | CI : epingler les versions des dependances (pytest 9 casse un test du… | 26 days ago |

<sub>Auto-updated by GitHub Actions · 2026-12-07</sub>
<!--NOW:END-->

## ⚙️ Stack

**ML / DL** Python · PyTorch · TensorFlow · scikit-learn · XGBoost · Whisper  
**GenAI** LangChain · LlamaIndex · Ollama · ChromaDB · Neo4j · RAG / GraphRAG · agents  
**Data** SQL · Kafka · Spark · Delta Lake · Airflow · DuckDB · MinIO  
**Engineering** FastAPI · Docker · Kubernetes · GitHub Actions · Linux · Java · C/C++ · JavaScript · Flutter

---

<div align="center">

**Open to a 4–6 month PFE internship from February 2027** — AI · ML · GenAI · Data Engineering · France or Casablanca

</div>
