# Quick Start Guide

## 🚀 Get Running in 3 Steps

### Step 1: Install Dependencies

```bash
# Backend
cd Backend
pip install -r requirements_api.txt
python -c "import nltk; nltk.download('punkt_tab')"

# Frontend
cd ../Frontend/frontend
npm install
cd ../..
```

### Step 2: Configure API Key

Edit `Backend/secrets.py`:
```python
currents_api_key = "YOUR_ACTUAL_API_KEY_HERE"
```

Get your free API key at: https://currentsapi.services/

### Step 3: Run!

```bash
./run.sh
```

Then open: **http://localhost:5173**

---

## 🔧 Manual Start (Alternative)

**Terminal 1:**
```bash
cd Backend
python api_server.py
```

**Terminal 2:**
```bash
cd Frontend/frontend
npm run dev
```

---

## ✅ Test Backend Only

```bash
cd Backend
python test_api.py
```

---

## 📝 What You'll See

1. **Search Interface** - Enter any news query
2. **BM25 Ranking** - Initial relevance scores
3. **Semantic Reranking** - Cosine similarity scores
4. **AI Detection** - Probability each article is AI-generated
5. **Article Snippets** - Preview before clicking

---

## 🎯 Example Queries

- "climate change"
- "artificial intelligence"
- "space exploration"
- "cryptocurrency"
- "renewable energy"

---

## 🐛 Common Issues

**Port already in use:**
```bash
# Kill process on port 4000
lsof -ti:4000 | xargs kill -9

# Kill process on port 5173
lsof -ti:5173 | xargs kill -9
```

**API key error:**
- Make sure you edited `Backend/secrets.py`
- Verify your key is active at currentsapi.services

**Model not found:**
- Ensure `best_cnn_model.pt` exists in `Backend/` directory

---

## 📊 System Flow

```
Query → Currents API → BM25 Rank → SBERT Rerank → AI Detect → Display
```

Enjoy! 🎉
