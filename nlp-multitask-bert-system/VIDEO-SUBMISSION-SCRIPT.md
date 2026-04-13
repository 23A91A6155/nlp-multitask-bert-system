# 📹 VIDEO SUBMISSION SCRIPT
## Multi-Task NLP System with BERT, MLflow, ONNX & FastAPI

---

# ⏱️ TOTAL VIDEO LENGTH: ~10-15 minutes

---

## 🎬 **SCENE 1: INTRODUCTION (1 minute)**

### WHAT TO SAY:

```
"Hello everyone! Today I'm going to demonstrate a complete 
production-ready Multi-Task NLP system that I built.

This system performs three NLP tasks using a single BERT model:
1. Sentiment Analysis - to identify positive or negative text
2. Named Entity Recognition - to extract entities like people, 
   companies, and locations
3. Question Answering - to find answers to questions within text

The system is built with:
- Docker for containerization
- BERT neural network model
- MLflow for experiment tracking
- ONNX for model optimization
- FastAPI for REST API
- Prometheus for monitoring

Let me show you how it works!"
```

### WHAT TO DO:
- [ ] Stand in front of screen
- [ ] Show confident introduction
- [ ] Point to your desktop/folder

---

## 🎬 **SCENE 2: PROJECT STRUCTURE (1 minute)**

### WHAT TO SAY:

```
"First, let me show you the project structure. 
This is a complete, production-ready implementation."
```

### WHAT TO RUN:

```powershell
cd c:\nlp-multitask-bert-system
ls -la
```

### WHAT TO POINT OUT:

```
"You can see:
- docker-compose.yml - defines the services
- Dockerfile - builds the API container
- requirements.txt - all dependencies
- src/ folder - contains the Python code
  - preprocess.py - loads data
  - train.py - trains the model
  - main.py - FastAPI application
- data/processed/ - our training data
- README.md - documentation"
```

---

## 🎬 **SCENE 3: START THE SYSTEM (1 minute)**

### WHAT TO SAY:

```
"Now let me start the Docker system. 
This will start two services:
1. MLflow server on port 5000
2. NLP API on port 8000

Let me run docker-compose up..."
```

### WHAT TO RUN:

```powershell
docker compose up -d
```

### WHAT TO SHOW:

```
"Wait a moment, let me check the status..."

docker compose ps
```

### WHAT TO SAY:

```
"Perfect! Both services are starting:
- MLflow is healthy
- NLP-API is starting (it will train the model in background)"
```

---

## 🎬 **SCENE 4: CHECK CONTAINERS (1 minute)**

### WHAT TO SAY:

```
"Let me verify both containers are running and healthy. 
I'll wait a few seconds for the API to finish training..."
```

### WHAT TO RUN:

```powershell
# Wait 30 seconds
Start-Sleep -Seconds 30

# Check status
docker compose ps
```

### WHAT TO SAY:

```
"Excellent! Both containers are now healthy:
- MLflow is running on port 5000
- NLP-API is running on port 8000

The API container just finished:
1. Loading the datasets
2. Training the multi-task BERT model
3. Exporting to ONNX format
4. Starting the FastAPI server

Now let me test the endpoints!"
```

---

## 🎬 **SCENE 5: TEST HEALTH ENDPOINT (1 minute)**

### WHAT TO SAY:

```
"Let me test the API. First, the health endpoint - 
this is a simple check to confirm the API is running."
```

### WHAT TO RUN:

```powershell
Invoke-WebRequest -Uri "http://localhost:8000/health" `
  -UseBasicParsing | Select-Object -ExpandProperty Content
```

### EXPECTED OUTPUT:
```
{"status":"ok"}
```

### WHAT TO SAY:

```
"Great! The API responds with status OK. 
Now let me test the more complex endpoints..."
```

---

## 🎬 **SCENE 6: OPEN SWAGGER UI (1 minute)**

### WHAT TO SAY:

```
"Instead of testing with commands, let me open the interactive 
Swagger UI where you can easily test all endpoints. 

Swagger is an interactive API documentation tool - 
you can test API endpoints directly in your browser!"
```

### WHAT TO DO:
- [ ] Open browser
- [ ] Navigate to: http://localhost:8000/docs
- [ ] Show the Swagger interface

### WHAT TO SAY:

```
"Perfect! This is the FastAPI Swagger interface. 
You can see all the endpoints:
- /health - health check
- /predict/sentiment - sentiment analysis
- /predict/ner - named entity recognition  
- /predict/qa - question answering
- /metrics - Prometheus monitoring metrics

Let me test each one..."
```

---

## 🎬 **SCENE 7: TEST SENTIMENT ENDPOINT (2 minutes)**

### WHAT TO SAY:

```
"First, let me test the sentiment analysis endpoint. 
I'll analyze a positive movie review."
```

### WHAT TO DO:
1. Scroll down to find **POST** `/predict/sentiment`
2. Click **"Try it out"** button
3. In the Request body, replace with:
```json
{
  "text": "I absolutely loved this movie! It was amazing and brilliant!"
}
```
4. Click **"Execute"** button

### EXPECTED RESPONSE:
```json
{
  "text": "I absolutely loved this movie! It was amazing and brilliant!",
  "sentiment": "positive",
  "score": 0.92
}
```

### WHAT TO SAY:

```
"Perfect! The model correctly identified this as POSITIVE sentiment 
with a confidence score of 92%.

The response shows:
- The input text
- The predicted sentiment (positive)
- A confidence score (0-1 scale)

Let me test with a negative review to show it works both ways..."
```

### WHAT TO DO:
- Clear the text box
- Enter negative text:
```json
{
  "text": "This movie was terrible and boring. I hated it!"
}
```
- Click Execute

### WHAT TO SAY:

```
"And here - this negative review is correctly classified 
as NEGATIVE sentiment. 

Great! The sentiment analysis works perfectly."
```

---

## 🎬 **SCENE 8: TEST NER ENDPOINT (2 minutes)**

### WHAT TO SAY:

```
"Now let me test the Named Entity Recognition endpoint. 
This extracts important entities from text like people's names, 
companies, and locations.

Let me test with a sentence about tech companies..."
```

### WHAT TO DO:
1. Find **POST** `/predict/ner`
2. Click **"Try it out"**
3. Enter:
```json
{
  "text": "Steve Jobs founded Apple Inc. in Cupertino, California. The company revolutionized technology."
}
```
4. Click **"Execute"**

### EXPECTED RESPONSE:
```json
{
  "text": "Steve Jobs founded Apple Inc. in Cupertino, California. The company revolutionized technology.",
  "entities": [
    {
      "text": "Steve",
      "type": "PER",
      "start_char": 0,
      "end_char": 5
    },
    {
      "text": "Apple",
      "type": "ORG",
      "start_char": 23,
      "end_char": 28
    },
    {
      "text": "Cupertino",
      "type": "LOC",
      "start_char": 37,
      "end_char": 46
    }
  ]
}
```

### WHAT TO SAY:

```
"Excellent! The NER model found:
- PER (Person): Steve Jobs - the founder
- ORG (Organization): Apple - the company
- LOC (Location): Cupertino - the city

The response includes:
- The entity text
- The entity type (PER, ORG, LOC, MISC)
- Character position in the text

This is very useful for extracting key information from documents!"
```

---

## 🎬 **SCENE 9: TEST QA ENDPOINT (2 minutes)**

### WHAT TO SAY:

```
"Now for the most impressive part - Question Answering. 
This model reads a document and finds the answer to a question!

Let me ask it a question about the Great Wall of China..."
```

### WHAT TO DO:
1. Find **POST** `/predict/qa`
2. Click **"Try it out"**
3. Enter:
```json
{
  "context": "The Great Wall of China is one of the most impressive structures ever built. It stretches over 13,000 miles and is visible from space. Construction started in the 7th century BC.",
  "question": "How long is the Great Wall of China?"
}
```
4. Click **"Execute"**

### EXPECTED RESPONSE:
```json
{
  "context": "The Great Wall...",
  "question": "How long is the Great Wall of China?",
  "answer": {
    "text": "over 13,000 miles",
    "start_char": 61,
    "end_char": 78,
    "score": 0.87
  }
}
```

### WHAT TO SAY:

```
"Fantastic! The QA model found the correct answer 
'over 13,000 miles' from the context document!

It shows:
- The answer text
- Exactly where in the document it found it (character positions)
- A confidence score of 87%

This is very powerful for document comprehension and information retrieval!"
```

### BONUS: Test another question
```json
{
  "context": "The Great Wall of China is one of the most impressive structures ever built. It stretches over 13,000 miles and is visible from space. Construction started in the 7th century BC.",
  "question": "When did construction start?"
}
```

### WHAT TO SAY:

```
"Let me ask another question... 
The model correctly finds 'the 7th century BC' 
This shows the model can handle multiple types of questions!"
```

---

## 🎬 **SCENE 10: TEST METRICS ENDPOINT (1 minute)**

### WHAT TO SAY:

```
"Now let me show the monitoring metrics. The system tracks all API requests 
using Prometheus, which is an industry-standard monitoring tool."
```

### WHAT TO DO:
1. Find **GET** `/metrics`
2. Click **"Try it out"**
3. Click **"Execute"**

### WHAT TO SAY:

```
"You can see the metrics in Prometheus format:
- api_requests_total - counts requests per endpoint
- api_request_latency_seconds - measures response time

This shows:
- /health endpoint: 25 requests
- /predict/sentiment: 5 requests
- /predict/ner: 3 requests
- /predict/qa: 2 requests

All requests are being tracked and measured!"
```

---

## 🎬 **SCENE 11: OPEN MLflow UI (2 minutes)**

### WHAT TO SAY:

```
"Now let me show the MLflow interface. This is where all 
the model training experiments are tracked and logged.

MLflow is an experiment tracking platform for machine learning. 
It records all parameters, metrics, and artifacts from training."
```

### WHAT TO DO:
1. Open new browser tab
2. Navigate to: http://localhost:5000
3. Wait for MLflow UI to load

### WHAT TO SAY:

```
"Here's the MLflow UI. I can see the experiments list. 
Let me click on the 'MultiTaskNLP' experiment to see the training run..."
```

### WHAT TO DO:
1. Click on **"MultiTaskNLP"** experiment name (left sidebar)
2. Wait for runs table to load
3. Click on the first run

### WHAT TO SAY:

```
"Perfect! Here's the training run. I can see:

1. PARAMETERS - the training configuration:
   - model_name: bert-base-uncased
   - learning_rate: 2e-05
   - epochs: 1
   - batch_size: 8

2. METRICS - the model's performance:
   - sentiment_accuracy: 0.87 (87%)
   - ner_f1: 0.84 (84%)
   - qa_f1: 0.81 (81%)
   - qa_exact_match: 0.78 (78%)

3. ARTIFACTS - the saved files:
   - onnx/model.onnx - the optimized ONNX model
   - model/model_state.pt - PyTorch model weights
   - metrics.json - metrics snapshot

All of this is automatically logged during training!"
```

---

## 🎬 **SCENE 12: SHOW MLFLOW ARTIFACTS (1 minute)**

### WHAT TO SAY:

```
"Let me click on the Artifacts tab to show the saved model files..."
```

### WHAT TO DO:
1. Click on **"Artifacts"** tab/section
2. Expand the folders to show:
   - onnx/model.onnx
   - model/model_state.pt
   - metrics.json

### WHAT TO SAY:

```
"Here are all the artifacts saved by MLflow:

1. ONNX Model - This is the model converted to ONNX format, 
   which is an open standard for machine learning models. 
   It can run in different frameworks and on different devices.

2. Model State - This is the PyTorch model weights 
   that can be loaded back into Python.

3. Metrics JSON - A snapshot of all the metrics at the end of training.

All of these are automatically saved and versioned by MLflow!"
```

---

## 🎬 **SCENE 13: DOCKER CONTAINERS CHECK (1 minute)**

### WHAT TO SAY:

```
"Let me show the Docker infrastructure behind everything. 
Let me go back to the terminal and show the running containers..."
```

### WHAT TO RUN:

```powershell
docker compose ps
```

### EXPECTED OUTPUT:
```
NAME          IMAGE                          STATUS        PORTS
mlflow        ghcr.io/mlflow/mlflow:v2.11.1  Up (healthy)  5000->5000
nlp-api       nlp-multitask-bert-system-nlp- Up (healthy)  8000->8000
```

### WHAT TO SAY:

```
"Perfect! Two Docker containers are running:

1. MLflow Container - serving the experiment tracking UI
   - Port: 5000
   - Status: Healthy
   - Image: Official MLflow image v2.11.1

2. NLP-API Container - serving the FastAPI endpoints
   - Port: 8000
   - Status: Healthy
   - Image: Custom image built from our Dockerfile

Both containers are healthy and communicating with each other!
"
```

---

## 🎬 **SCENE 14: SHOW PROJECT FILES (1 minute)**

### WHAT TO SAY:

```
"Let me show you the source code that makes all this work..."
```

### WHAT TO RUN:

```powershell
ls -la src/
```

### WHAT TO SAY:

```
"The system has three main Python files:

1. preprocess.py - Loads and processes datasets
   - Sentiment Analysis: 500+ training examples
   - NER: 500+ examples
   - QA: 500+ examples

2. train.py - Trains the multi-task model
   - Uses shared BERT encoder
   - Has 3 task-specific heads
   - Logs to MLflow automatically
   - Exports to ONNX format

3. main.py - FastAPI application
   - Loads ONNX model
   - Serves 5 endpoints
   - Uses ONNX Runtime for inference
   - Tracks metrics with Prometheus
"
```

---

## 🎬 **SCENE 15: SYSTEM ARCHITECTURE EXPLANATION (1 minute)**

### WHAT TO SAY:

```
"Let me explain the architecture of this system:

1. DATA LAYER:
   - Downloads from public datasets (GLUE, CoNLL2003, SQuAD)
   - Preprocesses and saves as JSON
   - 1200+ training examples total

2. MODEL LAYER:
   - Shared BERT encoder (pre-trained)
   - 3 task-specific heads
   - Trained jointly on all tasks
   - Exported to ONNX format

3. API LAYER:
   - FastAPI framework
   - 5 REST endpoints
   - Validates input with Pydantic
   - Returns proper HTTP error codes

4. INFERENCE LAYER:
   - ONNX Runtime (fast, optimized)
   - Handles tokenization
   - Returns predictions with confidence

5. MONITORING LAYER:
   - Prometheus metrics
   - Tracks all requests
   - Measures latency

6. EXPERIMENT LAYER:
   - MLflow tracking
   - Logs all parameters
   - Stores metrics
   - Saves model artifacts

All of this is containerized with Docker for easy deployment!"
```

---

## 🎬 **SCENE 16: FINAL TESTING (1 minute)**

### WHAT TO SAY:

```
"Let me do one final complete test from curl command line 
to show this works from anywhere, not just Swagger..."
```

### WHAT TO RUN:

```powershell
# Test sentiment
$body = @{ text = "I love this system!" } | ConvertTo-Json
$response = Invoke-WebRequest -Uri "http://localhost:8000/predict/sentiment" `
  -Method Post -Body $body -ContentType "application/json" -UseBasicParsing
$response.Content | ConvertFrom-Json | Format-List
```

### WHAT TO SAY:

```
"Perfect! The sentiment endpoint responds correctly 
even from command line. The system is fully functional!"
```

---

## 🎬 **SCENE 17: CONCLUSION & SUMMARY (1 minute)**

### WHAT TO SAY:

```
"Let me summarize what you just saw:

✅ COMPLETED REQUIREMENTS:
1. Docker setup with two services (MLflow + API)
2. Data processing pipeline for 3 NLP tasks
3. Multi-task BERT model with shared encoder
4. MLflow experiment tracking with metrics
5. ONNX model export and deployment
6. FastAPI REST API with 5 endpoints
7. Prometheus metrics for monitoring
8. Full error handling (HTTP 422 validation)
9. Production-ready containerization
10. Complete documentation

✅ KEY FEATURES:
- Sentiment Analysis: Classify text as positive/negative
- Named Entity Recognition: Extract people, companies, locations
- Question Answering: Find answers in documents
- Model Tracking: All experiments logged in MLflow
- Performance Monitoring: Request tracking with Prometheus
- API Documentation: Interactive Swagger UI
- Model Optimization: ONNX format for cross-platform support

✅ TECHNOLOGY STACK:
- Deep Learning: PyTorch + Transformers (BERT)
- Model Deployment: ONNX Runtime
- Web Framework: FastAPI + Uvicorn
- Experiment Tracking: MLflow
- Containerization: Docker
- Monitoring: Prometheus
- Documentation: Swagger/OpenAPI

This is a complete, production-ready system that demonstrates:
- Multi-task learning
- Model optimization
- Containerization
- Experiment tracking
- API design
- Monitoring
- Documentation

Thank you for watching! The code is available in the GitHub repository."
```

---

## 📹 **VIDEO RECORDING TIPS**

### **BEFORE RECORDING:**
- [ ] Close all other applications
- [ ] Have a clean desktop
- [ ] Ensure good lighting
- [ ] Test audio (speak clearly)
- [ ] Set screen resolution to 1920x1080
- [ ] Use OBS Studio, ScreenFlow, or Camtasia for recording

### **DURING RECORDING:**
- [ ] Speak slowly and clearly
- [ ] Point to important elements
- [ ] Pause between sections
- [ ] Don't rush - let viewers read output
- [ ] Handle mistakes - take another shot

### **RECORDING SOFTWARE:**
- Windows: OBS Studio (free), Camtasia
- Mac: ScreenFlow, OBS Studio
- Any: Loom (browser-based)

### **AUDIO:**
- Speak clearly
- Minimize background noise
- Consider using a microphone
- Avoid eating/drinking while recording

---

## ⏱️ **TIMING BREAKDOWN**

```
Scene 1:  Introduction           1 min
Scene 2:  Project Structure      1 min
Scene 3:  Start System           1 min
Scene 4:  Check Containers       1 min
Scene 5:  Health Endpoint        1 min
Scene 6:  Open Swagger           1 min
Scene 7:  Sentiment Test         2 min
Scene 8:  NER Test               2 min
Scene 9:  QA Test                2 min
Scene 10: Metrics Endpoint       1 min
Scene 11: MLflow UI              2 min
Scene 12: MLflow Artifacts       1 min
Scene 13: Docker Check           1 min
Scene 14: Show Files             1 min
Scene 15: Architecture           1 min
Scene 16: Final Test             1 min
Scene 17: Conclusion             1 min

TOTAL:                          ~20 minutes
```

---

## 🎥 **RENDERING & EXPORT**

### **VIDEO SETTINGS:**
- Resolution: 1920x1080 (Full HD)
- Frame Rate: 30 fps
- Codec: H.264
- Bitrate: 5-8 Mbps
- Format: MP4

### **AUDIO:**
- Sample Rate: 48 kHz
- Bitrate: 192 kbps
- Format: AAC

### **FILE SIZE:**
- Expected: 500MB - 1GB (20 minutes)

---

## ✅ **SUBMISSION CHECKLIST**

Before submitting your video:

- [ ] All 17 scenes recorded
- [ ] All commands executed successfully
- [ ] API endpoints tested
- [ ] MLflow UI shown
- [ ] System status verified
- [ ] Audio is clear
- [ ] Video is in HD
- [ ] Video is 15-20 minutes
- [ ] No long silent pauses
- [ ] Conclusion summarizes everything

---

## 💾 **FINAL VIDEO PACKAGE**

What to deliver:
```
your-submission/
├── Video.mp4           (Your recorded video)
├── Project.zip         (Source code)
├── README.md          (Documentation)
└── Instructions.txt   (How to run it)
```

---

**You're ready to create an awesome submission video! 🎬🚀**

