# 🧠 Supply Chain Agent Swarm

<p align="center">
  <img src="https://img.shields.io/badge/python-3.9+-blue.svg" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/license-MIT-green.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/supply--chain-AI-orange.svg" alt="AI">
  <img src="https://img.shields.io/badge/status-production--ready-brightgreen.svg" alt="Production Ready">
  <img src="https://img.shields.io/badge/PRs-welcome-blue.svg" alt="PRs Welcome">
</p>

> **Multi-agent swarm intelligence for supply chain optimization**

<p align="center">
  <em>A Quantisage Open Source Project — Enterprise-grade supply chain intelligence</em>
</p>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Architecture](#-architecture)
- [Problem Statement](#-problem-statement)
- [Solution Deep Dive](#-solution-deep-dive)
- [Quick Start](#-quick-start)
- [Code Examples](#-code-examples)
- [Academic Foundation](#-academic-foundation)
- [Author](#-about-the-author)

---

## 📋 Overview

**Supply Chain Agent Swarm** addresses a critical challenge in modern supply chain management. This implementation combines rigorous academic methodology with production-ready Python code designed for enterprise deployment.

Based on: **Professor Gerard Cachon**, Wharton

Multi-agent swarm intelligence for supply chain optimization. In today's volatile supply chain environment — marked by geopolitical disruptions, climate risks, demand volatility, and rapid digitization — organizations need tools that go beyond traditional spreadsheet-based analysis.

### ✨ Key Capabilities

- Production-ready Python implementation with clean, extensible architecture
- Academically grounded methodology from world-class research institutions
- Configurable parameters for enterprise-scale operations (1K to 100K+ SKUs)
- Comprehensive output metrics with sensitivity analysis and trade-off curves
- API-ready design for integration with ERP, WMS, TMS, and planning systems
- Fully transparent algorithms — no black boxes, every decision is explainable

---

## 🏗️ Architecture

```mermaid
flowchart TB
    subgraph Data Sources
        A1[📊 ERP/WMS] --> B[Data Lake]
        A2[🌐 Market Data] --> B
        A3[📡 IoT Sensors] --> B
    end
    subgraph AI Engine
        B --> C1[🔍 Feature Engineering]
        C1 --> C2[🧠 ML Model Training]
        C2 --> C3[🚀 Model Deployment]
    end
    subgraph Agent Layer
        C3 --> D1[🤖 Planning Agent]
        C3 --> D2[🤖 Procurement Agent]
        C3 --> D3[🤖 Logistics Agent]
    end
    D1 & D2 & D3 --> E[🎛️ Orchestrator]
    E --> F[📋 Autonomous Decisions]
    style E fill:#fff9c4
    style F fill:#c8e6c9
```

### Process Flow

```mermaid
stateDiagram-v2
    [*] --> Sense: New data
    Sense --> Analyze: Features
    Analyze --> Predict: ML inference
    Predict --> Decide: Action selection
    Decide --> Act: Execute
    Act --> Learn: Observe
    Learn --> Sense: Update
```

---

## ❗ Problem Statement

### The Challenge

Supply chain AI is a persistent operational challenge with direct impact on cost, service, and resilience:

| Impact Area | Without Optimization | With Optimization | Improvement |
|-------------|---------------------|-------------------|-------------|
| **Cost** | Baseline | 15-30% reduction | Significant |
| **Service Level** | 85-90% | 96-99% | +6-14 pts |
| **Working Capital** | Over-invested | Right-sized | 20-40% freed |
| **Decision Speed** | Days/weeks | Minutes/hours | 10-50x faster |
| **Risk Exposure** | Reactive | Proactive | 60-80% fewer disruptions |

The complexity compounds when you consider:
- **Scale**: Thousands of SKUs × hundreds of locations × 365 days = millions of decisions per year
- **Uncertainty**: Demand volatility, supply disruptions, lead time variability, price fluctuations
- **Dependencies**: Upstream and downstream ripple effects across multi-tier networks
- **Constraints**: Capacity limits, budget constraints, regulatory requirements, sustainability targets

> *"Supply chains compete, not companies. The supply chain that can sense, plan, and respond fastest — wins."*

---

## ✅ Solution Deep Dive

### Methodology

This implementation follows a structured six-phase approach:

1. **Data Ingestion & Validation** — Load operational data, validate completeness, handle missing values, detect outliers
2. **Exploratory Analysis** — Statistical profiling, distribution analysis, correlation identification, pattern detection
3. **Model Construction** — Build the core analytical model with configurable parameters and business rule constraints
4. **Solution Computation** — Execute the algorithm with convergence monitoring and solution quality metrics
5. **Sensitivity Analysis** — Systematic parameter variation to understand solution robustness and critical drivers
6. **Results & Deployment** — Generate actionable outputs with clear recommendations and expected impact quantification





---

## 🚀 Quick Start

### Prerequisites

| Requirement | Version | Purpose |
|-------------|---------|---------|
| Python | 3.9+ | Runtime |
| pip | Latest | Package management |
| Git | 2.0+ | Version control |

### Installation

```bash
# Clone the repository
git clone https://github.com/virbahu/supply-chain-agent-swarm.git
cd supply-chain-agent-swarm

# Create virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Run
python agent_swarm.py
```

---

## 💻 Code Examples

### Basic Usage

```python
from supply_chain_agent_swarm import *

# Run with default parameters
result = main()
print(result)
```

### Advanced Configuration

```python
# Customize for your environment
# See source code docstrings for full parameter reference
```

---

## 📦 Dependencies

```
numpy
```

---

## 📚 Academic Foundation

Based on: **Professor Gerard Cachon**, Wharton

---

---

## 👤 About the Author

**Virbahu Jain** — Founder & CEO, [Quantisage](https://quantisage.com)

> *Building the AI Operating System for Scope 3 emissions management and supply chain decarbonization.*

| | |
|---|---|
| 🎓 **Education** | MBA, Kellogg School of Management, Northwestern University |
| 🏭 **Experience** | 20+ years across manufacturing, life sciences, energy & public sector |
| 🌍 **Global Reach** | Supply chain operations across five continents |
| 📝 **Research** | Peer-reviewed publications on AI in sustainable supply chains |

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

<p align="center">
  <sub>Part of the <b>Quantisage Open Source Initiative</b> | AI × Supply Chain × Climate</sub>
</p>
