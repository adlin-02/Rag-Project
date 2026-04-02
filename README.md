# FinOps Controller

AI-powered cloud cost optimization dashboard using CrewAI agents, semantic chunking, and LangChain evaluation.

## Features
- Analyzes VM telemetry for rightsizing, anomalies, and scheduling opportunities
- Real-time Streamlit UI with metrics (VM count, total cost, savings potential)
- Semantic chunking of time-series data for MCP (Model Context Protocol)
- 5 LangChain evaluators: QA, Relevance, Coherence, Conciseness, Helpfulness
- Groq LLaMA-3.1-8B inference with rate limiting
- Dataset API for Google Drive CSV import

## Architecture
```
app.py (Streamlit UI)
├── data_ingest.py (semantic chunks + summaries)
├── agent.py (3 CrewAI agents: Rightsizing, Anomaly, Scheduling)
├── evaluation.py (LangChain metrics)
├── dataset_api.py (FastAPI CSV endpoint)
└── ground_truth.py (5 eval queries)
```

## Quick Start

1. **Clone & Environment**
```bash
git clone <repo>
cd finops-controller
cp .env.example .env
# Add GROQ_API_KEY=your_key
```

2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

3. **Start Services**
```bash
# Terminal 1: Dataset API
uvicorn dataset_api:app --host 127.0.0.1 --port 8000 --reload

# Terminal 2: Streamlit
streamlit run app.py
```

4. **Access Dashboard**
- UI: http://localhost:8501
- Dataset: http://localhost:8000/dataset

## File Structure
| File | Purpose |
|------|---------|
| `app.py` | Production Streamlit dashboard  [ppl-ai-file-upload.s3.amazonaws](https://ppl-ai-file-upload.s3.amazonaws.com/web/direct-files/attachments/83648782/0c40c1d4-1f0c-4125-aa92-839a92120a40/app.py) |
| `agent.py` | CrewAI FinOps agents  [ppl-ai-file-upload.s3.amazonaws](https://ppl-ai-file-upload.s3.amazonaws.com/web/direct-files/attachments/83648782/3f8f2675-5876-434e-bab6-86cc67846bb7/agent.py) |
| `data_ingest.py` | Semantic chunking pipeline  [ppl-ai-file-upload.s3.amazonaws](https://ppl-ai-file-upload.s3.amazonaws.com/web/direct-files/attachments/83648782/38b7bc21-a41d-46dd-a143-0c10b3f7a3c8/data_ingest.py) |
| `evaluation.py` | LangChain eval metrics  [ppl-ai-file-upload.s3.amazonaws](https://ppl-ai-file-upload.s3.amazonaws.com/web/direct-files/attachments/83648782/0882b813-5d07-44f7-89ca-2b0c0887f1f5/evaluation.py) |
| `dataset_api.py` | FastAPI dataset endpoint  [ppl-ai-file-upload.s3.amazonaws](https://ppl-ai-file-upload.s3.amazonaws.com/web/direct-files/attachments/83648782/7215c03b-a83d-48c6-b47e-63c0dd3aacb2/dataset_api.py) |
| `ground_truth.py` | Eval test cases  [ppl-ai-file-upload.s3.amazonaws](https://ppl-ai-file-upload.s3.amazonaws.com/web/direct-files/attachments/83648782/4f57088f-4639-49bb-878c-5a8d284f950a/ground_truth.py) |

## Environment Variables
```bash
GROQ_API_KEY=your_groq_key_here
```

## Usage Examples
**Ask natural questions:**
- "Which VMs should be downsized?"
- "Find idle machines for scheduling"
- "Show cost anomalies by environment"

**Auto-evaluation** triggers for ground truth queries with 5 metrics display.

## MCP Status
- ✅ **CONNECTED**: Semantic chunks ready (len(summaries) > 0)
- ❌ **DISCONNECTED**: No data chunks [ppl-ai-file-upload.s3.amazonaws](https://ppl-ai-file-upload.s3.amazonaws.com/web/direct-files/attachments/83648782/0c40c1d4-1f0c-4125-aa92-839a92120a40/app.py)

## Production Deployment
```bash
# Docker (recommended)
docker-compose up -d

# PM2/Supervisor for API
pm2 start ecosystem.config.js
```

## Tech Stack
- **Frontend**: Streamlit (glassmorphism UI)
- **Agents**: CrewAI + Groq LLaMA-3.1-8B
- **Eval**: LangChain (QA + 4 criteria)
- **Data**: Pandas semantic chunking
- **API**: FastAPI + gdown (Google Drive)
- **Infra**: Docker-ready, .env config

## Metrics Displayed
| Metric | Formula |
|--------|---------|
| VM Count | `df['vm_id'].nunique()` |
| Monthly Cost | `df['total_cost'].sum()` |
| Savings Potential | `total_cost * 0.18` |
| Optimization Score | Hard-coded 82/100 |

## Troubleshooting
- **MCP DISCONNECTED**: Check dataset API at http://127.0.0.1:8000/dataset
- **RateLimitError**: Agents auto-retry after 8s [ppl-ai-file-upload.s3.amazonaws](https://ppl-ai-file-upload.s3.amazonaws.com/web/direct-files/attachments/83648782/3f8f2675-5876-434e-bab6-86cc67846bb7/agent.py)
- **No GROQ_KEY**: Evaluation falls back to default scores [ppl-ai-file-upload.s3.amazonaws](https://ppl-ai-file-upload.s3.amazonaws.com/web/direct-files/attachments/83648782/0882b813-5d07-44f7-89ca-2b0c0887f1f5/evaluation.py)

## Future Work
- Dynamic optimization score (ML-based)
- Multi-cloud support (AWS/GCP)
- Agent memory/persistence
- Export recommendations CSV
