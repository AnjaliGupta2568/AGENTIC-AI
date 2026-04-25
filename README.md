# 🤖 Phi Agents — Multi-LLM Agent Examples

A collection of AI agent examples built with [Phidata](https://docs.phidata.com/), demonstrating single agents, multi-agent teams, Streamlit UIs, and local LLMs via Ollama — across Groq, OpenAI, and Google Gemini.

---

## 📁 Project Structure

```
phi-agents-project/
├── agents/
│   ├── 1_groq_agent.py                      # Basic Groq agent — NVIDIA stock query
│   ├── 2_groq_agent_streamlit.py             # Groq + Streamlit — stock comparison UI
│   ├── 3_groq_multiagents.py                 # Groq + YFinance multi-tool agent
│   ├── 4_multiagents_financial.py            # 3-agent financial pipeline (CLI)
│   ├── 5_multiagent_financial_analysis_app.py# 3-agent financial pipeline (Streamlit)
│   ├── 6_llm_multiagent_cricket.py           # Cricket team agent (Groq)
│   ├── 7_cricket_agents_openai.py            # Cricket team agent (OpenAI)
│   ├── 8_cricket_agent_gemini.py             # Cricket team agent (Gemini)
│   ├── 9_cricket_app_agent.py                # Cricket Streamlit app (OpenAI)
│   ├── 10_news_agents.py                     # Financial news agent (Groq)
│   ├── 11_ollama_agents_streamlit.py         # Local LLM via Ollama (no API key)
│   └── openai_agents.py                      # OpenAI web + finance team agent
├── notebooks/
│   └── phi_with_gemini.ipynb                 # Gemini quickstart notebook
├── .env.example                              # API key template
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚡ Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/phi-agents-project.git
cd phi-agents-project
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up API keys

```bash
cp .env.example .env
# Edit .env and add your actual API keys
```

---

## 🔑 API Keys

| Provider | Required by | Get yours at |
|---|---|---|
| **Groq** (free) | Files 1–6, 10 | [console.groq.com](https://console.groq.com) |
| **OpenAI** | Files 7, 9, openai_agents | [platform.openai.com](https://platform.openai.com/api-keys) |
| **Google Gemini** | File 8, notebook | [aistudio.google.com](https://aistudio.google.com/app/apikey) |
| **Ollama** (local) | File 11 | [ollama.com](https://ollama.com/download) — no key needed |

---

## 🚀 Running the Examples

### CLI agents

```bash
python agents/1_groq_agent.py
python agents/3_groq_multiagents.py
python agents/4_multiagents_financial.py
python agents/6_llm_multiagent_cricket.py
```

### Streamlit apps

```bash
streamlit run agents/2_groq_agent_streamlit.py
streamlit run agents/5_multiagent_financial_analysis_app.py
streamlit run agents/9_cricket_app_agent.py
streamlit run agents/11_ollama_agents_streamlit.py
```

### Ollama (local LLM — no API key required)

```bash
# Install Ollama from https://ollama.com/download, then:
ollama pull mistral
ollama serve

# In a new terminal:
streamlit run agents/11_ollama_agents_streamlit.py
```

---

## 🧠 What Each Agent Does

| File | LLM | Tools | Description |
|---|---|---|---|
| `1_groq_agent` | Groq | — | Basic agent answering a stock question |
| `2_groq_agent_streamlit` | Groq | YFinance | Streamlit UI for stock comparison |
| `3_groq_multiagents` | Groq | YFinance | Multi-tool agent with company symbol resolver |
| `4_multiagents_financial` | Groq | DuckDuckGo | News → Market → Sentiment pipeline (CLI) |
| `5_multiagent_financial_analysis_app` | Groq | DuckDuckGo | Same pipeline with Streamlit UI |
| `6_llm_multiagent_cricket` | Groq | DuckDuckGo | Cricket team agent (scores, stats, news) |
| `7_cricket_agents_openai` | OpenAI GPT-4o | DuckDuckGo | Same cricket team using GPT-4o |
| `8_cricket_agent_gemini` | Gemini | DuckDuckGo | Same cricket team using Gemini |
| `9_cricket_app_agent` | OpenAI GPT-4o | DuckDuckGo | Cricket Streamlit app |
| `10_news_agents` | Groq | DuckDuckGo | Financial news fetcher |
| `11_ollama_agents_streamlit` | Ollama (local) | DuckDuckGo | Fully local, no external API needed |
| `openai_agents` | OpenAI GPT-4o | DuckDuckGo + YFinance | Web + finance team agent |

---

## 🛡️ Security Notes

- **Never commit your `.env` file** — it is listed in `.gitignore`
- Use `.env.example` as a template; actual keys go in `.env` only
- Rotate any API keys that were previously exposed in public code

---

## 📦 Tech Stack

- [Phidata](https://docs.phidata.com/) — agent framework
- [Groq](https://groq.com/) — fast LLM inference (LLaMA 3.3 70B)
- [OpenAI](https://openai.com/) — GPT-4o
- [Google Gemini](https://ai.google.dev/) — Gemini 2.0 Flash
- [Ollama](https://ollama.com/) — local LLM runner
- [Streamlit](https://streamlit.io/) — web UI framework
- [YFinance](https://pypi.org/project/yfinance/) — stock data
- [DuckDuckGo Search](https://pypi.org/project/duckduckgo-search/) — web search

---

## 📄 License

MIT License — feel free to use and adapt these examples.
