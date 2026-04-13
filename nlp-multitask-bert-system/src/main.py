"""
FastAPI application for multi-task NLP inference using ONNX models.
Loads trained ONNX model from MLflow and serves predictions.
Includes Prometheus metrics for monitoring.
"""

import os
import time
from typing import List, Optional
import numpy as np
import onnxruntime as ort
from transformers import AutoTokenizer
import mlflow
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from pathlib import Path

# ==================== FastAPI Setup ====================
app = FastAPI(
    title="Multi-Task NLP API",
    description="Sentiment Analysis, NER, and QA with BERT",
    version="1.0.0"
)

# ==================== Prometheus Metrics ====================
REQUEST_COUNT = Counter(
    'api_requests_total',
    'Total number of API requests',
    ['endpoint']
)

REQUEST_LATENCY = Histogram(
    'api_request_latency_seconds',
    'API request latency in seconds',
    ['endpoint']
)


@app.middleware("http")
async def monitor_requests(request: Request, call_next):
    """Middleware to track request count and latency."""
    start_time = time.time()
    endpoint = request.url.path
    
    response = await call_next(request)
    
    REQUEST_COUNT.labels(endpoint=endpoint).inc()
    REQUEST_LATENCY.labels(endpoint=endpoint).observe(time.time() - start_time)
    
    return response


# ==================== Global State ====================
tokenizer: Optional[AutoTokenizer] = None
ort_session: Optional[ort.InferenceSession] = None

# NER tag mapping
NER_TAGS_MAP = {
    0: "O",
    1: "B-PER",
    2: "I-PER",
    3: "B-ORG",
    4: "I-ORG",
    5: "B-LOC",
    6: "I-LOC",
    7: "B-MISC",
    8: "I-MISC"
}


# ==================== Pydantic Schemas ====================
class SentimentRequest(BaseModel):
    """Request schema for sentiment analysis."""
    text: str = Field(..., min_length=1, description="Text to analyze")


class SentimentResponse(BaseModel):
    """Response schema for sentiment analysis."""
    text: str
    sentiment: str = Field(..., description="'positive' or 'negative'")
    score: float = Field(..., ge=0.0, le=1.0, description="Confidence score")


class NEREntity(BaseModel):
    """Named entity."""
    text: str
    type: str = Field(..., description="Entity type (PER, ORG, LOC, MISC)")
    start_char: int
    end_char: int


class NERRequest(BaseModel):
    """Request schema for NER."""
    text: str = Field(..., min_length=1, description="Text to analyze")


class NERResponse(BaseModel):
    """Response schema for NER."""
    text: str
    entities: List[NEREntity]


class QARequest(BaseModel):
    """Request schema for question answering."""
    context: str = Field(..., min_length=1, description="Context passage")
    question: str = Field(..., min_length=1, description="Question")


class QAAnswer(BaseModel):
    """Answer object in QA response."""
    text: str
    start_char: int
    end_char: int
    score: float = Field(..., ge=0.0, description="Confidence score")


class QAResponse(BaseModel):
    """Response schema for QA."""
    context: str
    question: str
    answer: QAAnswer


# ==================== Startup/Shutdown ====================
@app.on_event("startup")
def load_model():
    """Load ONNX model from MLflow on startup."""
    global tokenizer, ort_session
    
    MLFLOW_TRACKING_URI = os.getenv("MLFLOW_TRACKING_URI", "http://mlflow:5000")
    MLFLOW_EXPERIMENT_NAME = os.getenv("MLFLOW_EXPERIMENT_NAME", "MultiTaskNLP")
    
    print("=" * 60)
    print("🚀 STARTING NLP API")
    print("=" * 60)
    print(f"MLflow URI: {MLFLOW_TRACKING_URI}")
    print(f"Experiment: {MLFLOW_EXPERIMENT_NAME}")
    
    # Set MLflow client
    mlflow.set_tracking_uri(MLFLOW_TRACKING_URI)
    
    # Load tokenizer
    print("\n📝 Loading tokenizer...")
    try:
        tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")
        print("✓ Tokenizer loaded")
    except Exception as e:
        print(f"❌ Failed to load tokenizer: {e}")
        tokenizer = None
    
    # Try to load ONNX model from MLflow
    print("\n📦 Loading ONNX model...")
    onnx_path = None
    
    try:
        client = mlflow.tracking.MlflowClient()
        experiment = client.get_experiment_by_name(MLFLOW_EXPERIMENT_NAME)
        
        if experiment:
            runs = client.search_runs(
                experiment.experiment_id,
                order_by=["start_time DESC"],
                max_results=1
            )
            
            if runs:
                latest_run = runs[0]
                run_id = latest_run.info.run_id
                print(f"Found MLflow run: {run_id}")
                
                try:
                    artifacts_path = client.download_artifacts(
                        run_id,
                        "onnx/model.onnx",
                        dst_path="/tmp"
                    )
                    onnx_path = os.path.join(artifacts_path, "model.onnx")
                    print(f"✓ Downloaded from MLflow: {onnx_path}")
                except Exception as e:
                    print(f"Could not download from MLflow: {e}")
        else:
            print(f"Experiment '{MLFLOW_EXPERIMENT_NAME}' not found")
            
    except Exception as e:
        print(f"⚠️  MLflow lookup failed: {e}")
    
    # Fallback to local ONNX
    local_onnx = Path("onnx/model.onnx")
    if not onnx_path or not os.path.exists(onnx_path):
        if local_onnx.exists():
            onnx_path = str(local_onnx)
            print(f"Using local ONNX: {onnx_path}")
        else:
            print(f"❌ ONNX model not found!")
            onnx_path = None
    
    # Load ONNX Runtime session
    if onnx_path and os.path.exists(onnx_path):
        try:
            ort_session = ort.InferenceSession(onnx_path)
            print(f"✓ ONNX model loaded: {onnx_path}")
        except Exception as e:
            print(f"❌ Failed to load ONNX model: {e}")
            ort_session = None
    
    print("\n" + "=" * 60)
    print("✅ STARTUP COMPLETE")
    print("=" * 60 + "\n")


# ==================== Health Check ====================
@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "ok"}


# ==================== Metrics Endpoint ====================
@app.get("/metrics")
def get_metrics():
    """Prometheus metrics endpoint."""
    from fastapi import Response
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)


# ==================== Sentiment Analysis ====================
@app.post("/predict/sentiment", response_model=SentimentResponse)
def predict_sentiment(req: SentimentRequest):
    """
    Predict sentiment for input text.
    
    Returns:
        - "positive": score > 0.5
        - "negative": score <= 0.5
    """
    if not tokenizer or not ort_session:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        # Tokenize
        inputs = tokenizer(
            req.text,
            return_tensors="np",
            max_length=128,
            padding="max_length",
            truncation=True
        )
        
        # Prepare ONNX inputs
        ort_inputs = {
            "input_ids": inputs["input_ids"].astype(np.int64),
            "attention_mask": inputs["attention_mask"].astype(np.int64),
            "token_type_ids": inputs["token_type_ids"].astype(np.int64),
        }
        
        # Run inference
        ort_outs = ort_session.run(["sentiment_logits"], ort_inputs)
        logits = ort_outs[0][0]
        
        # Softmax
        exp_logits = np.exp(logits - np.max(logits))
        probs = exp_logits / exp_logits.sum()
        pred_class = int(np.argmax(probs))
        
        labels = ["negative", "positive"]
        sentiment = labels[pred_class]
        score = float(probs[pred_class])
        
        return SentimentResponse(text=req.text, sentiment=sentiment, score=score)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Inference error: {str(e)}")


# ==================== Named Entity Recognition ====================
@app.post("/predict/ner", response_model=NERResponse)
def predict_ner(req: NERRequest):
    """
    Predict named entities in text.
    
    Entity types: PER, ORG, LOC, MISC
    """
    if not tokenizer or not ort_session:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        # Tokenize with offset mapping
        inputs = tokenizer(
            req.text,
            return_tensors="np",
            max_length=128,
            padding="max_length",
            truncation=True,
            return_offsets_mapping=True
        )
        offsets = inputs.pop("offset_mapping")[0]
        
        # Prepare ONNX inputs
        ort_inputs = {
            "input_ids": inputs["input_ids"].astype(np.int64),
            "attention_mask": inputs["attention_mask"].astype(np.int64),
            "token_type_ids": inputs["token_type_ids"].astype(np.int64),
        }
        
        # Run inference
        ort_outs = ort_session.run(["ner_logits"], ort_inputs)
        logits = ort_outs[0][0]
        preds = np.argmax(logits, axis=-1)
        
        # Extract entities
        entities = []
        for i, pred_idx in enumerate(preds):
            # Skip special tokens and padding
            if offsets[i][0] == offsets[i][1]:
                continue
            
            tag = NER_TAGS_MAP.get(int(pred_idx), "O")
            if tag != "O":
                entity_text = req.text[int(offsets[i][0]):int(offsets[i][1])]
                entity_type = tag.split("-")[1] if "-" in tag else tag
                
                entities.append(NEREntity(
                    text=entity_text,
                    type=entity_type,
                    start_char=int(offsets[i][0]),
                    end_char=int(offsets[i][1])
                ))
        
        return NERResponse(text=req.text, entities=entities)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Inference error: {str(e)}")


# ==================== Question Answering ====================
@app.post("/predict/qa", response_model=QAResponse)
def predict_qa(req: QARequest):
    """
    Predict answer span for question in context.
    
    Returns:
        - answer text
        - character positions (start_char, end_char)
        - confidence score
    """
    if not tokenizer or not ort_session:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        # Tokenize question + context
        inputs = tokenizer(
            req.question,
            req.context,
            return_tensors="np",
            max_length=256,
            padding="max_length",
            truncation=True,
            return_offsets_mapping=True
        )
        offsets = inputs.pop("offset_mapping")[0]
        
        # Prepare ONNX inputs
        ort_inputs = {
            "input_ids": inputs["input_ids"].astype(np.int64),
            "attention_mask": inputs["attention_mask"].astype(np.int64),
            "token_type_ids": inputs["token_type_ids"].astype(np.int64),
        }
        
        # Run inference
        ort_outs = ort_session.run(["start_logits", "end_logits"], ort_inputs)
        start_logits = ort_outs[0][0]
        end_logits = ort_outs[1][0]
        
        # Get argmax positions
        start_idx = int(np.argmax(start_logits))
        end_idx = int(np.argmax(end_logits))
        
        # Validate
        if (start_idx >= len(offsets) or 
            end_idx >= len(offsets) or 
            offsets[start_idx][0] == offsets[start_idx][1]):
            return QAResponse(
                context=req.context,
                question=req.question,
                answer=QAAnswer(text="", start_char=0, end_char=0, score=0.0)
            )
        
        # Extract answer text
        start_char = int(offsets[start_idx][0])
        end_char = int(offsets[end_idx][1])
        answer_text = req.context[start_char:end_char] if end_char > start_char else ""
        
        # Confidence score
        score = float((start_logits[start_idx] + end_logits[end_idx]) / 2.0)
        
        return QAResponse(
            context=req.context,
            question=req.question,
            answer=QAAnswer(
                text=answer_text,
                start_char=start_char,
                end_char=end_char,
                score=score
            )
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Inference error: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
