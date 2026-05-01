# 🏆 Support Triage Agent — HackerRank Orchestrate

## 🚀 Overview
This project is a terminal-based AI support triage agent that processes support tickets across:
- HackerRank
- Claude (Anthropic)
- Visa

It uses a hybrid RAG pipeline + Claude API to generate safe, structured responses.

---

## ⚙️ Features
- Hybrid Retrieval (BM25 + Embeddings)
- Safety Filtering (prompt injection + malicious detection)
- Company Inference (auto-detect if not given)
- Structured Output (Pydantic validation)
- Escalation Logic for sensitive issues
- Logging (log.txt for AI judge evaluation)
- Language Detection
- Confidence-based escalation

---

## 🧠 Architecture
1. Safety Check
2. Company Inference
3. Retrieval (Hybrid RAG)
4. LLM Processing (Claude)
5. Output Validation
6. Logging

---

## 🛠️ Setup

```bash
pip install -r code/requirements.txt