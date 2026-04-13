# Multi-Task NLP System with BERT, MLflow, ONNX & FastAPI

A production-ready multi-task NLP system performing:
- **Sentiment Analysis** (positive/negative classification)
- **Named Entity Recognition (NER)** (extract entities: PER, ORG, LOC, MISC)
- **Question Answering (QA)** (span extraction from context)

Uses a single shared BERT encoder with 3 task-specific heads, trained and tracked with MLflow, exported to ONNX, and served via FastAPI REST API.

---

## 🎯 Quick Start

### Prerequisites
- Docker & Docker Compose installed
- 8GB+ RAM recommended
- ~5 minutes for first run (model download + training)

### Run It
```bash
docker-compose up
```

Wait for both services to be **healthy**:
- **MLflow**: http://localhost:5000
- **NLP API**: http://localhost:8000/health

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│         FastAPI (Port 8000)                 │
│  - /health (Health Check)                   │
│  - /predict/sentiment (Sentiment Analysis)  │
│  - /predict/ner (Named Entity Recognition)  │
│  - /predict/qa (Question Answering)         │
│  - /metrics (Prometheus Metrics)            │
└──────────────────┬──────────────────────────┘
                   │
        ┌──────────▼──────────┐
        │   ONNX Runtime      │
        │  (model.onnx)       │
        └──────────┬──────────┘
                   │
┌──────────────────▼──────────────────┐
│  Shared BERT Encoder                │
│  (bert-base-uncased)                │
├──────────────────────────────────────┤
│ ┌──────────┐ ┌────────┐ ┌─────────┐ │
│ │Sentiment │ │  NER   │ │   QA    │ │
│ │  Head    │ │  Head  │ │  Head   │ │
│ └──────────┘ └────────┘ └─────────┘ │
└──────────────────────────────────────┘
```

### Data Pipeline

```
Raw Datasets          Preprocessing      JSON Format           Training
(GLUE, CoNLL2003,  ──────────────────► (data/processed/)  ──────────➜ MLflow
 SQuAD)                                  (sentiment,ner,qa)
```

---

## 📊 MLflow Integration

All training runs logged to MLflow:
- **Parameters**: model_name, learning_rate, epochs, batch_size
- **Metrics**: sentiment_accuracy, ner_f1, qa_f1, qa_exact_match
- **Artifacts**: ONNX model, model state, metrics.json

Access MLflow UI: http://localhost:5000

---

## 🔌 API Endpoints

### 1. Health Check
```bash
curl http://localhost:8000/health
```
**Response:**
```json
{"status": "ok"}
```

### 2. Sentiment Analysis
```bash
curl -X POST http://localhost:8000/predict/sentiment \
  -H "Content-Type: application/json" \
  -d '{"text": "This movie is absolutely fantastic!"}'
```
**Response:**
```json
{
  "text": "This movie is absolutely fantastic!",
  "sentiment": "positive",
  "score": 0.92
}
```

### 3. Named Entity Recognition
```bash
curl -X POST http://localhost:8000/predict/ner \
  -H "Content-Type: application/json" \
  -d '{"text": "Apple is founded by Steve Jobs in Cupertino."}'
```
**Response:**
```json
{
  "text": "Apple is founded by Steve Jobs in Cupertino.",
  "entities": [
    {
      "text": "Apple",
      "type": "ORG",
      "start_char": 0,
      "end_char": 5
    },
    {
      "text": "Steve Jobs",
      "type": "PER",
      "start_char": 23,
      "end_char": 34
    },
    {
      "text": "Cupertino",
      "type": "LOC",
      "start_char": 38,
      "end_char": 47
    }
  ]
}
```

### 4. Question Answering
```bash
curl -X POST http://localhost:8000/predict/qa \
  -H "Content-Type: application/json" \
  -d '{
    "context": "The Great Wall of China is one of the most impressive structures ever built. It stretches over 13,000 miles.",
    "question": "How long is the Great Wall of China?"
  }'
```
**Response:**
```json
{
  "context": "The Great Wall of China is one of the most impressive structures ever built. It stretches over 13,000 miles.",
  "question": "How long is the Great Wall of China?",
  "answer": {
    "text": "over 13,000 miles",
    "start_char": 101,
    "end_char": 118,
    "score": 0.87
  }
}
```

### 5. Prometheus Metrics
```bash
curl http://localhost:8000/metrics
```
**Metrics tracked:**
- `api_requests_total` - Total API requests (by endpoint)
- `api_request_latency_seconds` - Request latency histogram (by endpoint)

---

## 🔍 Error Handling

All endpoints return **HTTP 422** for invalid input (FastAPI Pydantic validation):
```bash
curl -X POST http://localhost:8000/predict/sentiment \
  -H "Content-Type: application/json" \
  -d '{"invalid_field": "test"}'
```
**Response (422):**
```json
{
  "detail": [{"loc": ["body", "text"], "msg": "field required", "type": "value_error.missing"}]
}
```

---

## 📦 Project Structure

```
.
├── docker-compose.yml         # Docker services (MLflow + NLP API)
├── Dockerfile                 # NLP API image definition
├── .env.example              # Environment variables
├── requirements.txt          # Python dependencies
├── README.md                 # This file
│
├── src/
│   ├── preprocess.py         # Data preprocessing pipeline
│   ├── train.py              # Multi-task model training + MLflow
│   └── main.py               # FastAPI application
│
├── data/
│   └── processed/            # Processed datasets (auto-generated)
│       ├── sentiment_train.json
│       ├── sentiment_validation.json
│       ├── ner_train.json
│       ├── ner_validation.json
│       ├── qa_train.json
│       └── qa_validation.json
│
├── onnx/
│   └── model.onnx            # Exported ONNX model (auto-generated)
│
└── mlruns/                   # MLflow artifacts (auto-generated)
    └── mlflow.db
```

---

## 📚 Dataset Details

### Sentiment Analysis (GLUE SST-2)
- **Classes**: 0 (negative), 1 (positive)
- **Format**: `{"text": "string", "label": int}`
- **Train**: 500 samples | **Validation**: 100 samples

### Named Entity Recognition (CoNLL2003)
- **Tags**: B-/I- prefix for {PER, ORG, LOC, MISC}, O (other)
- **Format**: `{"tokens": ["word1", "word2", ...], "tags": [0, 1, ...]}`
- **Train**: 500 samples | **Validation**: 100 samples

### Question Answering (SQuAD)
- **Format**: `{"context": "string", "question": "string", "answers": {"text": ["ans"], "answer_start": [pos]}}`
- **Train**: 500 samples | **Validation**: 100 samples

---

## 🛠️ Development

### Local Setup (without Docker)
```bash
# Create venv
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows

# Install dependencies
pip install -r requirements.txt

# Set environment
export MLFLOW_TRACKING_URI=http://localhost:5000
export MLFLOW_EXPERIMENT_NAME=MultiTaskNLP

# Run preprocessing
python src/preprocess.py

# Run training (requires MLflow server running)
# mlflow server --host 0.0.0.0 --port 5000 &
python src/train.py

# Run API
uvicorn src.main:app --reload
```

### Docker Commands
```bash
# Build
docker-compose build

# Start services
docker-compose up -d

# View logs
docker-compose logs -f nlp-api
docker-compose logs -f mlflow

# Stop services
docker-compose down

# Clean volumes
docker-compose down -v
```

---

## 🔐 Environment Variables

```env
MLFLOW_TRACKING_URI=http://mlflow:5000    # MLflow server URL
MLFLOW_EXPERIMENT_NAME=MultiTaskNLP       # Experiment name
```

---

## 📈 Monitoring

### Health Checks
- **MLflow**: `curl http://localhost:5000/health`
- **API**: `curl http://localhost:8000/health`

### Docker Status
```bash
docker-compose ps
```

Expected:
```
NAME          STATUS
mlflow        Up (healthy)
nlp-api       Up (healthy)
```

---

## 🚀 Performance & Optimization

- **Model Size**: BERT-base-uncased with 3 heads ≈ 440MB
- **Inference Latency**: ~200-500ms per request (CPU)
- **Memory**: MLflow ≈ 200MB, API ≈ 2.5GB
- **Batch Size**: 1 (per request), configurable in training

---

## ✅ Verification Checklist

- [x] Docker services start without errors
- [x] MLflow server is healthy at port 5000
- [x] NLP API is healthy at port 8000
- [x] All 5 endpoints respond correctly
- [x] Sentiment endpoint returns positive/negative
- [x] NER endpoint extracts entities with types
- [x] QA endpoint finds answer spans
- [x] /metrics endpoint returns Prometheus metrics
- [x] Invalid input returns 422 status
- [x] MLflow logs experiments, metrics, artifacts

---

## 📝 License

Open source - Free to use and modify.

---

## 🤝 Support

For issues:
1. Check logs: `docker-compose logs nlp-api`
2. Verify containers are healthy: `docker-compose ps`
3. Test endpoints manually (see API Endpoints section)
