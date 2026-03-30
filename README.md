# 📰 CrewAI Multi-Agent News Intelligence System

## 📌 Overview

This project is a **multi-agent AI system** built using **CrewAI** that automatically collects, validates, analyzes, and generates news articles from reliable sources.

Instead of relying on a single AI model, this system uses **multiple specialized agents**, each responsible for a specific stage in the news pipeline.

---

## 🧠 Architecture

The system follows a **pipeline-based multi-agent architecture**:

```
User Input (Topic)
        ↓
[Source Finder Agent]
        ↓
[News Collector Agent]
        ↓
[Validator Agent]
        ↓
[Analyzer Agent]
        ↓
[Article Generator Agent]
        ↓
Final News Report
```

---

## 🤖 Agents

### 1. Source Finder Agent

* Identifies **reputed sources** based on topic
* Filters sources like BBC, ESPN, Reuters, etc.

---

### 2. News Collector Agent

* Uses web search tools
* Collects **relevant and recent news**
* Labels each news item with its source

---

### 3. Source Validator Agent

* Verifies credibility of sources
* Removes unreliable or mismatched information
* Ensures **data integrity**

---

### 4. Source Analyzer Agent

* Extracts **key insights**
* Identifies trends and important events
* Summarizes information

---

### 5. Article Generator Agent

* Converts analyzed data into a **structured news article**
* Produces clear, readable output

---

## ⚙️ Tech Stack

* **Python**
* **CrewAI** (multi-agent orchestration)
* **OpenRouter** (LLM provider)
* **LangChain Tools / CrewAI Tools** (web search)
* **dotenv** (environment management)

---

## 📂 Project Structure

```
project/
│
├── agent.py        # Agent definitions
├── task.py         # Task definitions
├── main.py         # Execution pipeline
├── .env            # API keys (not committed)
└── README.md
```

---

## 🚀 How It Works

1. User inputs a topic (e.g., *"Indian Premier League"*)
2. System identifies trusted sources
3. Collects latest news from web
4. Filters and validates information
5. Analyzes content
6. Generates a final news article

---

## ▶️ Installation

```bash
pip install crewai openai python-dotenv langchain-community duckduckgo-search
```

---

## 🔑 Environment Setup

Create a `.env` file:

```env
OPENAI_API_KEY=your_openrouter_api_key
OPENAI_BASE_URL=https://openrouter.ai/api/v1
```

---

## ▶️ Run the Project

```bash
python main.py
```

Then enter a topic:

```
Enter the news you want: Indian Premier League
```

---

## ⚠️ Known Issues

* High token usage may cause **OpenRouter credit errors (402)**
* Multi-agent pipelines increase cost due to context chaining

---

## 🛠️ Optimizations

* Reduce `max_tokens` in LLM config
* Limit task output size
* Use fewer agents for cost efficiency
* Prefer lightweight models (e.g., Mixtral)

---

## 🌟 Key Features

* Multi-agent architecture
* Real-time news collection
* Source validation system
* Structured article generation
* Modular and extensible design

---

## 🚀 Future Improvements

* Add **memory (store past news)**
* Implement **fake news detection**
* Build **Streamlit UI**
* Integrate **vector database (RAG)**
* Add **real-time API endpoints (FastAPI)**

---

## 📌 Use Cases

* News summarization systems
* AI research assistants
* Content generation pipelines
* Automated journalism tools

---

## 🧠 Key Learning

This project demonstrates how **AI systems evolve from single-model responses to multi-agent collaborative workflows**, enabling more structured, reliable, and scalable intelligence systems.

---

## 👤 Author

Developed as part of an exploration into **AI Agents, LLM orchestration, and production-grade AI systems**.

---
