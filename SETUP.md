# News Retrieval & AI Detection - Setup Guide

## Prerequisites
- Python 3.8+
- Node.js 16+
- Currents API key (get from https://currentsapi.services/)

## Setup Instructions

### 1. Backend Setup

```bash
cd Backend

# Install Python dependencies
pip install -r requirements_api.txt

# Configure API key
# Edit secrets.py and add your Currents API key:
# currents_api_key = "YOUR_ACTUAL_API_KEY"

# Download NLTK data (run once)
python -c "import nltk; nltk.download('punkt_tab')"
```

### 2. Frontend Setup

```bash
cd Frontend/frontend

# Install Node dependencies
npm install
```

### 3. Model Files

Ensure these model files exist in the Backend directory:
- `best_cnn_model.pt` (AI detection model)
- Other required model files

## Running the Application

### Option 1: Run Everything Together (Recommended)

```bash
# From the AI directory root
chmod +x run.sh
./run.sh
```

This will start:
- Backend API at http://127.0.0.1:4000
- Frontend at http://localhost:5173

### Option 2: Run Separately

**Terminal 1 - Backend:**
```bash
cd Backend
python api_server.py
```

**Terminal 2 - Frontend:**
```bash
cd Frontend/frontend
npm run dev
```

## Testing the API

Once running, test the backend:

```bash
curl "http://127.0.0.1:4000/api/search?q=technology&top_k=5"
```

## Usage

1. Open http://localhost:5173 in your browser
2. Enter a search query (e.g., "climate change", "technology news")
3. Click Search
4. View ranked results with:
   - BM25 scores
   - Cosine similarity scores
   - AI detection scores
   - Article snippets

## Troubleshooting

**Backend won't start:**
- Check if port 4000 is available
- Verify all dependencies are installed
- Ensure secrets.py has valid API key

**Frontend won't start:**
- Check if port 5173 is available
- Run `npm install` again
- Clear node_modules and reinstall

**No results returned:**
- Verify Currents API key is valid
- Check backend logs for errors
- Try a different search query

**Model loading errors:**
- Ensure best_cnn_model.pt exists in Backend directory
- Check PyTorch installation

## Architecture

```
User Query → Frontend (React)
    ↓
FastAPI Backend
    ↓
1. Articles.retrieve_articles() → Fetch from Currents API
2. rank_articles() → BM25 ranking
3. SBERRanker.rerank() → Semantic reranking
4. AIBertDetector.predict_proba() → AI detection
    ↓
JSON Response → Frontend Display
```

## API Endpoints

### GET /api/search

**Parameters:**
- `q` (required): Search query
- `top_k` (optional, default=10): Number of results
- `rerank` (optional, default=true): Enable semantic reranking
- `model` (optional, default="mpnet"): Embedding model

**Response:**
```json
{
  "items": [
    {
      "id": "article_0",
      "title": "Article Title",
      "source": "News Source",
      "url": "https://...",
      "publishedAt": "2025-10-27",
      "bm25": 7.42,
      "cosine": 0.83,
      "aiScore": 0.22,
      "snippet": "Article preview..."
    }
  ]
}
```
