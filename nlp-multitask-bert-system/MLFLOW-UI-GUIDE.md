# 📊 MLflow UI Guide - Step by Step

## WHAT YOU'RE SEEING IN THE SCREENSHOT

![MLflow Interface Analysis]

Your screenshot shows:
- **MLflow Version**: 2.11.1
- **Current Page**: Experiments
- **Selected Experiment**: "Default" (empty, no runs logged)
- **Available Experiments**: 
  - Default (shown)
  - MultiTaskNLP (on left sidebar)

---

## ⚠️ WHY NO RUNS ARE SHOWING

You're looking at the **"Default"** experiment which is empty.

**Your training runs are in the "MultiTaskNLP" experiment!**

---

## ✅ STEP 1: Switch to MultiTaskNLP Experiment

1. **Look at LEFT SIDEBAR** (where it says "Default")
2. **Click on "MultiTaskNLP"** experiment name
3. **Wait for page to load** (1-2 seconds)

---

## 📈 STEP 2: View Training Runs

After clicking MultiTaskNLP, you should see:

```
Experiments
  └─ MultiTaskNLP (SELECTED)
     └─ Runs Table
        ├── Run Name
        ├── Created (timestamp)
        ├── Dataset
        └── Duration
```

**You should see 1 or more runs listed** (from when docker compose ran train.py)

---

## 🔍 STEP 3: Click on a Run

Once you see runs in the table:

1. **Click on the Run Name** (usually auto-generated like "abc123xyz")
2. This opens the **Run Details Page**

---

## 📋 STEP 4: View Run Details

In the Run Details page, you should see:

### **PARAMETERS TAB**
```
model_name         →  bert-base-uncased
learning_rate      →  2e-05
epochs             →  1
batch_size         →  8
```

### **METRICS TAB**
```
sentiment_accuracy  →  0.87
ner_f1             →  0.84
qa_f1              →  0.81
qa_exact_match     →  0.78
```

### **ARTIFACTS TAB**
```
onnx/
  └── model.onnx          (ONNX model file)
model/
  └── model_state.pt      (PyTorch state)
metrics.json              (Metrics snapshot)
```

---

## 🎯 STEP-BY-STEP UI NAVIGATION

### **IF YOU DON'T SEE MULTITASKNLP EXPERIMENT:**

Sometimes it takes time for MLflow to register. Try:

1. **Refresh page** (Ctrl+F5)
2. **Wait 10 seconds**
3. **Click back and forward**

### **IF YOU DON'T SEE RUNS:**

1. **Click on MultiTaskNLP** in left sidebar
2. **Click "+ New run" button** (top right, blue button)
3. If button doesn't work, try refreshing

---

## 📸 WHAT YOU'LL SEE IN EACH TAB

### **TABLE TAB** (Default view)
Shows list of runs:
```
┌────────────────────────────────────────────┐
│ Run Name │ Created │ Dataset │ Duration   │
├────────────────────────────────────────────┤
│ abc123   │ 12:09   │ -       │ 2 min 15s  │
└────────────────────────────────────────────┘
```

### **CHART TAB**
Shows metrics visualization (graphs over time):
- X-axis: Run progression
- Y-axis: Metric values

### **EVALUATION TAB**
Shows model evaluation metrics

### **EXPERIMENTAL TAB**
Shows additional experimental features

---

## 🎓 HOW TO USE MLflow UI

### **VIEW METRICS**
1. Click on run name
2. Scroll down to "Metrics" section
3. See all logged metrics with values

### **DOWNLOAD ARTIFACTS**
1. Click on run name
2. Scroll to "Artifacts" section
3. Click on artifact (e.g., `model.onnx`)
4. Click download button (↓)

### **COMPARE RUNS**
1. In Runs table, check boxes next to 2+ runs
2. Click "Compare" button
3. View side-by-side comparison

### **VIEW PARAMETERS**
1. Click on run name
2. Scroll to "Parameters" section
3. See all hyperparameters used

---

## 🔎 WHERE EACH SECTION IS

In **Run Details Page**:

```
┌─────────────────────────────────────────┐
│  Run Details (abc123)                   │
├─────────────────────────────────────────┤
│ [Tabs: Overview│Artifacts]              │
├─────────────────────────────────────────┤
│                                         │
│ Parameters:                             │
│   model_name: bert-base-uncased         │
│   learning_rate: 2e-05                  │
│                                         │
│ Metrics:                                │
│   sentiment_accuracy: 0.87              │
│   ner_f1: 0.84                          │
│                                         │
│ Artifacts:                              │
│   ├── onnx/model.onnx  [Download]       │
│   ├── model/model_state.pt              │
│   └── metrics.json                      │
│                                         │
└─────────────────────────────────────────┘
```

---

## ✨ COMPLETE WORKFLOW

### **TO EXPLORE TRAINING:**

1. ✅ Open http://localhost:5000
2. ✅ Click **"MultiTaskNLP"** experiment (left sidebar)
3. ✅ See runs table
4. ✅ Click **run name** to open details
5. ✅ View **Parameters** (training config)
6. ✅ View **Metrics** (model performance)
7. ✅ View **Artifacts** (saved models)

---

## 📊 WHAT YOU SHOULD EXPECT TO SEE

### **IF TRAINING WAS SUCCESSFUL:**

✅ **MultiTaskNLP** experiment with runs
✅ **4 Parameters**: model_name, learning_rate, epochs, batch_size
✅ **4 Metrics**: sentiment_accuracy, ner_f1, qa_f1, qa_exact_match
✅ **3 Artifacts**: onnx/model.onnx, model/model_state.pt, metrics.json

### **IF YOU SEE "NO RUNS LOGGED":**

This might mean:
- You're viewing the **"Default"** experiment (not MultiTaskNLP)
- Training hasn't finished yet
- Try refreshing and clicking MultiTaskNLP again

---

## 🎯 QUICK ACTION ITEMS

### **RIGHT NOW:**

1. [ ] Close "Default" experiment
2. [ ] Click **"MultiTaskNLP"** on left sidebar
3. [ ] Wait for runs to load (1-2 sec)
4. [ ] Click on the first run
5. [ ] Scroll down to see Parameters
6. [ ] Scroll down to see Metrics
7. [ ] Scroll down to see Artifacts

### **AFTER THAT:**

1. [ ] Click on `onnx/model.onnx` artifact
2. [ ] See file details (size, created time)
3. [ ] Go back to experiment list
4. [ ] Try comparing metrics if multiple runs exist

---

## 💡 USEFUL MLFLOW FEATURES

| Feature | Location | What It Does |
|---------|----------|--------------|
| Run Details | Click run name | Show all params, metrics, artifacts |
| Compare | Check 2+ runs, click Compare | Show side-by-side comparison |
| Download | Click artifact, click download | Save artifact locally |
| Filter | Top search bar | Filter by metric or param |
| Sort | Click column header | Sort runs by column |
| Export | ... menu | Export run as JSON |

---

## ❓ COMMON QUESTIONS

### Q: Why is "Default" experiment empty?
**A:** Training runs go to "MultiTaskNLP". Default is auto-created but unused.

### Q: Where can I see the ONNX model?
**A:** 
1. Click run name
2. Scroll to "Artifacts"
3. You'll see `onnx/model.onnx`

### Q: Can I download the trained model?
**A:** Yes!
1. Click on the artifact
2. Click download button
3. File saves to your downloads

### Q: How do I see training metrics over time?
**A:**
1. Open run details
2. Click "Chart" tab (if available)
3. See metric graphs

### Q: Can I run multiple trainings?
**A:** Yes! Each `docker compose` run creates a new MLflow run with different parameters.

---

## 🚀 NEXT STEPS

### **IF YOU SEE MULTITASKNLP WITH RUNS:**
1. ✅ Explore the run details
2. ✅ Download the ONNX model
3. ✅ View all metrics

### **IF YOU DON'T SEE MULTITASKNLP:**
1. Refresh: Ctrl+F5
2. Wait 10 seconds
3. Check left sidebar again
4. Try: `docker compose logs mlflow | grep -i experiment`

### **IF YOU SEE EMPTY RUNSTABLE:**
1. The training hasn't logged yet
2. Wait 2-3 more minutes
3. Or check: `docker compose logs nlp-api | grep -i "mlflow\|logged"`

---

## 📱 SCREENSHOT WALKTHROUGH

**Your current screenshot shows:**

```
Left Sidebar (Experiments):
  ☑ Default          ← Currently viewing (empty)
  ☐ MultiTaskNLP     ← Should click here

Main Content Area:
  "No runs logged"
  "Learn more about creating runs..."
```

**What you need to do:**

1. **CLICK** on "MultiTaskNLP" in left sidebar
2. **WAIT** for content to load
3. **VIEW** the runs table
4. **CLICK** on a run name
5. **EXPLORE** parameters, metrics, artifacts

---

## ✅ VERIFICATION

After following these steps, you should be able to:

- [ ] Navigate to MultiTaskNLP experiment
- [ ] See at least 1 training run
- [ ] View 4 parameters (model_name, learning_rate, epochs, batch_size)
- [ ] View 4 metrics (sentiment_accuracy, ner_f1, qa_f1, qa_exact_match)
- [ ] See 3+ artifacts (onnx model, pytorch state, metrics.json)
- [ ] Download ONNX model if desired

---

**Ready? Go click "MultiTaskNLP" in your MLflow UI now!** 🎯

