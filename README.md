# 📈 QuantIQ — High-Fidelity Autonomous Market Simulation

[![arXiv](https://img.shields.io/badge/Research-arXiv:2407.18957-B31B1B.svg?style=for-the-badge)](https://arxiv.org/pdf/2407.18957)
[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![LLM Platform](https://img.shields.io/badge/LLM-GPT--4%20%7C%20Gemini-blueviolet?style=for-the-badge&logo=openai&logoColor=white)](https://openai.com)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-success?style=for-the-badge)](https://github.com)

**QuantIQ** is a state-of-the-art multi-agent simulation framework designed to model complex financial market dynamics using Large Language Models (LLMs). Unlike traditional algorithmic simulations, QuantIQ leverages neural cognition to simulate human-like trading behavior, sentiment propagation, and macro-economic response.

---

## 🏛️ System Architecture

QuantIQ is built on a decoupled, asynchronous-ready architecture that balances high-throughput simulation with the high latency of LLM reasoning.

```mermaid
graph TD
    A[Orchestrator] --> B[Agent Pool]
    A --> C[Stock Logic Engine]
    A --> D[Secretary Validator]
    B -->|Reasoning| E[LLM API Context]
    E -->|JSON Response| D
    D -->|Validated Actions| C
    C -->|Market State| B
    B -->|Forum Sentiment| B
```

### Core Components
- **Orchestrator (`main.py`)**: Manages the 4-phase simulation lifecycle and ensures temporal consistency.
- **Cognitive Agents (`agent.py`)**: Individual LLM-powered entities with unique risk profiles (*Conservative, Aggressive, Balanced, Growth*).
- **Validation Layer (`secretary.py`)**: A structural integrity layer that parses, validates, and sanitizes LLM outputs into executable market orders.
- **Market Engine (`stock.py`)**: Handles price discovery, order matching (Bid/Ask), and corporate financial reporting.

---

## ⚡ Engineering Excellence

QuantIQ isn't just a script; it's a platform built with production-grade patterns:

1.  **Structural Telemetry**: Integrated logging sub-system with colored terminal output and persistent file-based audit trails.
2.  **Cognitive Diversity**: Randomized personality assignment ensures emergent market phenomena rather than uniform behavior.
3.  **Resilient Credit Model**: Implements a multi-term loan system with dynamic interest rates, bankruptcy cascades, and position liquidation.
4.  **Information Ecosystem**: Simulates "Market Forums" where agents share sentiment, creating a feedback loop between news, sentiment, and price.

---

## 🚀 Deployment Guide

### 1. Prerequisites
Ensure you have Python 3.9+ and a valid API key for OpenAI or Google Gemini.

```bash
# Clone the repository
git clone https://github.com/your-username/QuantIQ.git
cd QuantIQ

# Install dependencies
pip install -r requirements.txt
```

### 2. Environment Configuration
Configure your credentials via environment variables:

| Variable | Description |
| :--- | :--- |
| `OPENAI_API_KEY` | Required for GPT-4/GPT-3.5 models |
| `GOOGLE_API_KEY` | Required for Gemini models |

### 3. Execution
Launch the simulation suite with your preferred backbone model:

```bash
# Default (Gemini Pro)
python main.py

# High-Performance (GPT-4)
python main.py --model gpt-4
```

---

## 📊 Market Dynamics & Configuration

All simulation constants are centralized in `util.py` for easy adjustment:

*   **Market Horizon**: `TOTAL_DATE` (Default: 264 days)
*   **Agent Density**: `AGENTS_NUM` (Default: 50)
*   **Trading Frequency**: `TOTAL_SESSION` (Default: 3/day)
*   **Macro Shocks**: Preconfigured "Reserve Ratio Cuts" and "Rate Hikes" to test market resilience.

---

## 🔬 Research Implications

QuantIQ serves as a robust sandbox for:
*   **AI Safety & Alignment**: Observing how autonomous agents behave in resource-constrained environments.
*   **Macro-Policy Modeling**: Testing the propagation delay of interest rate changes in an LLM-driven market.
*   **Sentiment Analysis**: Quantifying the impact of peer-to-peer forum communication on asset volatility.

---

## 📖 Citation

If this framework powers your research, please cite the foundational paper:

```bibtex
@article{zhang2024ai,
  title     = {When AI Meets Finance (QuantIQ): Large Language Model-based Stock Trading in Simulated Real-world Environments},
  author    = {Zhang, Chong et al.},
  journal   = {arXiv preprint arXiv:2407.18957},
  year      = {2024}
}
```

---

<p align="center">
  <b>Built by Engineering Experts | Powered by LLMs | Driven by Data</b><br/>
  <i>QuantIQ — Redefining Financial Simulations</i>
</p>
