# 🧪 Testing Multi-Task NLP API in Swagger

## Step-by-Step Swagger Testing Guide

---

## 📖 STEP 1: Access Swagger UI

1. **Open your browser**
2. **Navigate to**: http://localhost:8000/docs
3. You should see the **FastAPI Swagger Interface**

*(Alternative: ReDoc at http://localhost:8000/redoc - for viewing docs, not testing)*

---

## ✅ STEP 2: Test /health Endpoint

### Find the Endpoint
- Look for **GET** `/health` (green button)
- It's usually at the top

### Click to Expand
- Click on the `/health` endpoint to expand it

### Try It Out
1. Click **"Try it out"** button (blue button on right)
2. NO parameters needed
3. Click **"Execute"** button (blue)

### Expected Response
```json
{
  "status": "ok"
}
```

**Status Code**: 200

---

## 🎭 STEP 3: Test /predict/sentiment Endpoint

### Find the Endpoint
- Look for **POST** `/predict/sentiment`
- It should be blue (POST operation)

### Click to Expand
- Click on `/predict/sentiment` to expand

### See Request Schema
- You'll see the required input format:
  ```
  {
    "text": "string"
  }
  ```

### Try It Out
1. Click **"Try it out"** button
2. In the **Request body** box, you'll see:
   ```json
   {
     "text": "string"
   }
   ```
3. **Replace** with a real sentiment text, e.g.:
   ```json
   {
     "text": "I absolutely love this movie! It's amazing!"
   }
   ```
4. Click **"Execute"** button

### Expected Response
```json
{
  "text": "I absolutely love this movie! It's amazing!",
  "sentiment": "positive",
  "score": 0.92
}
```

**Status Code**: 200

---

## 🏷️ STEP 4: Test /predict/ner Endpoint

### Find the Endpoint
- Look for **POST** `/predict/ner`

### Click to Expand
- Click on `/predict/ner`

### See Input Format
```
{
  "text": "string"
}
```

### Try It Out
1. Click **"Try it out"**
2. Replace the body with:
   ```json
   {
     "text": "Steve Jobs founded Apple in Cupertino, California. Tim Cook is the CEO."
   }
   ```
3. Click **"Execute"**

### Expected Response
```json
{
  "text": "Steve Jobs founded Apple in Cupertino, California. Tim Cook is the CEO.",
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
      "start_char": 22,
      "end_char": 27
    },
    {
      "text": "Cupertino",
      "type": "LOC",
      "start_char": 31,
      "end_char": 40
    }
  ]
}
```

**Status Code**: 200

**What to check:**
- ✓ Entities array has objects
- ✓ Each entity has: text, type, start_char, end_char
- ✓ Types are PER, ORG, LOC, or MISC

---

## ❓ STEP 5: Test /predict/qa Endpoint

### Find the Endpoint
- Look for **POST** `/predict/qa`

### Click to Expand
- Click on `/predict/qa`

### See Input Format
```
{
  "context": "string",
  "question": "string"
}
```

### Try It Out
1. Click **"Try it out"**
2. Replace the body with:
   ```json
   {
     "context": "The Great Wall of China is one of the most impressive structures ever built. It stretches over 13,000 miles and is visible from space.",
     "question": "How long is the Great Wall of China?"
   }
   ```
3. Click **"Execute"**

### Expected Response
```json
{
  "context": "The Great Wall of China is one of the most impressive structures ever built. It stretches over 13,000 miles and is visible from space.",
  "question": "How long is the Great Wall of China?",
  "answer": {
    "text": "over 13,000 miles",
    "start_char": 97,
    "end_char": 114,
    "score": 0.87
  }
}
```

**Status Code**: 200

**What to check:**
- ✓ Answer text is from context
- ✓ start_char and end_char point to answer in context
- ✓ score is between 0 and 1

---

## 📊 STEP 6: Test /metrics Endpoint

### Find the Endpoint
- Look for **GET** `/metrics`

### Click to Expand
- Click on `/metrics`

### Try It Out
1. Click **"Try it out"**
2. Click **"Execute"**

### Expected Response
You'll see **plain text** (Prometheus format):
```
# HELP api_requests_total Total number of API requests
# TYPE api_requests_total counter
api_requests_total{endpoint="/health"} 25.0
api_requests_total{endpoint="/predict/sentiment"} 5.0
api_requests_total{endpoint="/predict/ner"} 3.0
api_requests_total{endpoint="/predict/qa"} 2.0

# HELP api_request_latency_seconds API request latency in seconds
# TYPE api_request_latency_seconds histogram
...
```

**Status Code**: 200

**What to check:**
- ✓ Contains `api_requests_total` counter
- ✓ Contains `api_request_latency_seconds` histogram
- ✓ Endpoints are labeled (health, sentiment, ner, qa)

---

## ❌ STEP 7: Test Error Handling (422 Validation Error)

### Test Invalid Input
- Go to **POST** `/predict/sentiment`
- Click **"Try it out"**
- Replace body with invalid data (missing "text" field):
  ```json
  {
    "invalid_field": "test"
  }
  ```
- Click **"Execute"**

### Expected Response
**Status Code**: 422 (Unprocessable Entity)
```json
{
  "detail": [
    {
      "type": "missing",
      "loc": ["body", "text"],
      "msg": "Field required"
    }
  ]
}
```

---

## 💡 TESTING TIPS

### View Response Time
- After each request, look at the **Response** section
- You'll see `curl` command used
- Response headers show latency

### View Full Request/Response
- Scroll down to see **Responses** section
- Shows all response details including headers
- Click **"200"** or **"422"** to expand response

### Try Different Inputs
All endpoints accept different text:

**Sentiment Examples:**
```
"I hate this!"
"This is okay."
"Excellent work!"
```

**NER Examples:**
```
"Barack Obama was born in Hawaii."
"Microsoft is based in Redmond."
"I met John at the New York office."
```

**QA Examples:**
```
Context: "Paris is the capital of France."
Question: "What is the capital of France?"

Context: "The Eiffel Tower is 330 meters tall."
Question: "How tall is the Eiffel Tower?"
```

---

## 🔄 TEST WORKFLOW

**Recommended Testing Order:**

1. **First** → Test `/health` (simplest, no input)
2. **Second** → Test `/metrics` (simple output)
3. **Third** → Test `/predict/sentiment` (single text input)
4. **Fourth** → Test `/predict/ner` (more complex output)
5. **Fifth** → Test `/predict/qa` (most complex)
6. **Finally** → Test error handling (invalid 422)

---

## 📋 COMPLETE TESTING CHECKLIST

Use this to verify each endpoint:

### For /health
- [ ] Returns 200 status
- [ ] Response shows `{"status":"ok"}`

### For /predict/sentiment
- [ ] Returns 200 status
- [ ] Response has fields: text, sentiment, score
- [ ] sentiment is "positive" or "negative"
- [ ] score is between 0.0 and 1.0

### For /predict/ner
- [ ] Returns 200 status
- [ ] Response has: text, entities
- [ ] entities is an array
- [ ] Each entity has: text, type, start_char, end_char
- [ ] type is one of: PER, ORG, LOC, MISC

### For /predict/qa
- [ ] Returns 200 status
- [ ] Response has: context, question, answer
- [ ] answer has: text, start_char, end_char, score
- [ ] text is found inside context
- [ ] score is > 0

### For /metrics
- [ ] Returns 200 status
- [ ] Content-Type is text/plain
- [ ] Contains `api_requests_total`
- [ ] Contains `api_request_latency_seconds`

### For Error Handling
- [ ] Invalid input returns 422
- [ ] Response contains error details
- [ ] Error message is clear

---

## 🎯 SUCCESS INDICATORS

After running all tests, you should see:

✅ 5 successful endpoints (200 status)
✅ 1 error handling test (422 status)
✅ All responses match expected formats
✅ All metrics being tracked in /metrics

---

## 🆘 TROUBLESHOOTING

### Swagger page won't load
- Check: Is API running? `docker compose ps`
- Try: Refresh page (Ctrl+F5)

### Endpoints not showing
- Try: Scroll down in Swagger
- Or: Check different section (click "default" dropdown)

### Response shows error
- Read error message carefully
- Check your JSON format (use " not ')
- Try simpler text first

### Connection refused
- Verify: `docker compose ps` shows healthy
- Wait: Sometimes takes 30 seconds to start
- Restart: `docker compose restart nlp-api`

---

## 📸 WHAT YOU'LL SEE IN SWAGGER

```
GET
/health                           [Try it out]  [Execute]

Response:
Status: 200
{
  "status": "ok"
}
```

---

**Ready? Open http://localhost:8000/docs and start testing!** 🚀

