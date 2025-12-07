# News Retrieval & AI Detection System

A full-stack application that retrieves, ranks, and analyzes news articles using BM25, semantic reranking, and AI-generated content detection.

## 🎯 Features

- **News Retrieval**: Fetch articles from Currents API
- **BM25 Ranking**: Initial relevance scoring using Okapi BM25
- **Semantic Reranking**: SBERT-based cosine similarity reranking
- **AI Detection**: DistilBERT classifier to detect AI-generated content
- **Modern UI**: React frontend with real-time search and visualization

## 🏗️ Architecture

```
┌─────────────┐
│   Frontend  │  React + Vite + TailwindCSS
│  (Port 5173)│
└──────┬──────┘
       │ HTTP
       ↓
┌─────────────┐
│   Backend   │  FastAPI + Python
│  (Port 4000)│
└──────┬──────┘
       │
       ├─→ Currents API (News Retrieval)
       ├─→ BM25 Ranker (Initial Ranking)
       ├─→ SBERT Reranker (Semantic Similarity)
       └─→ AI Detector (Content Classification)
```

## 📦 Project Structure

```
AI/
├── Backend/
│   ├── api_server.py          # FastAPI server (main entry point)
│   ├── articles.py            # News retrieval & preprocessing
│   ├── bm25_ranker.py         # BM25 ranking implementation
│   ├── sbert_reranker.py      # Semantic reranking
│   ├── ai_detector.py         # AI detection model
│   ├── best_cnn_model.pt      # Trained AI detection model
│   ├── secrets.py             # API keys (configure this!)
│   └── requirements_api.txt   # Python dependencies
│
├── Frontend/
│   └── frontend/
│       ├── src/
│       │   ├── App.jsx        # Main React component
│       │   ├── api.js         # API client
│       │   └── ...
│       └── package.json       # Node dependencies
│
├── run.sh                     # Start both servers
├── QUICKSTART.md             # Quick setup guide
└── SETUP.md                  # Detailed setup guide
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- Currents API key ([Get one free](https://currentsapi.services/))

### Installation

```bash
# 1. Install backend dependencies
cd Backend
pip install -r requirements_api.txt
python -c "import nltk; nltk.download('punkt_tab')"

# 2. Configure API key
# Edit Backend/secrets.py and add your key:
# currents_api_key = "YOUR_KEY_HERE"

# 3. Install frontend dependencies
cd ../Frontend/frontend
npm install
cd ../..

# 4. Run everything
./run.sh
```

Open **http://localhost:5173** in your browser!

## 📖 Usage

### Search for News

1. Enter a query (e.g., "climate change", "technology")
2. Click "Search"
3. View results with:
   - **BM25 Score**: Keyword-based relevance
   - **Cosine Score**: Semantic similarity
   - **AI Score**: Probability of AI authorship (0-1)

### Adjust Parameters

- **Top K**: Number of results to display (1-20)
- **Rerank**: Enable/disable semantic reranking
- **Model**: Choose embedding model (MPNet/SBERT)

## 🔧 API Reference

### GET /api/search

Retrieve and rank news articles.

**Parameters:**
- `q` (string, required): Search query
- `top_k` (int, default=10): Number of results
- `rerank` (bool, default=true): Enable semantic reranking
- `model` (string, default="mpnet"): Embedding model

**Example:**
```bash
curl "http://127.0.0.1:4000/api/search?q=technology&top_k=5"
```

**Response:**
```json
{
  "items": [
    {
      "id": "article_0",
      "title": "Article Title",
      "source": "News Source",
      "url": "https://example.com/article",
      "publishedAt": "2025-10-27",
      "bm25": 7.42,
      "cosine": 0.83,
      "aiScore": 0.22,
      "snippet": "Article preview text..."
    }
  ]
}
```

## 🧪 Testing

### Test Backend API
```bash
cd Backend
python test_api.py
```

### Test Individual Components
```bash
# Test BM25 ranking
cd Backend
python bm25_ranker.py

# Test full pipeline
python main.py
```

## 🛠️ Development

### Run Backend Only
```bash
cd Backend
python api_server.py
```

### Run Frontend Only
```bash
cd Frontend/frontend
npm run dev
```

### Build Frontend for Production
```bash
cd Frontend/frontend
npm run build
```

## 📊 Pipeline Details

### 1. News Retrieval
- Uses Currents API to fetch articles
- Extracts full text using newspaper3k
- Tokenizes and stems content

### 2. BM25 Ranking
- Implements Okapi BM25 algorithm
- Ranks articles by keyword relevance
- Returns top K candidates

### 3. Semantic Reranking
- Uses SBERT (all-mpnet-base-v2)
- Computes cosine similarity between query and articles
- Reorders results by semantic relevance

### 4. AI Detection
- DistilBERT-based classifier
- Analyzes text paragraph-by-paragraph
- Returns probability of AI authorship

## 🐛 Troubleshooting

### Backend won't start
- Check if port 4000 is in use: `lsof -ti:4000`
- Verify API key in `Backend/secrets.py`
- Ensure all dependencies installed

### Frontend won't start
- Check if port 5173 is in use: `lsof -ti:5173`
- Run `npm install` again
- Clear cache: `rm -rf node_modules package-lock.json && npm install`

### No search results
- Verify Currents API key is valid
- Check backend logs for errors
- Try different search queries
- Ensure internet connection

### Model loading errors
- Verify `best_cnn_model.pt` exists in Backend/
- Check PyTorch installation: `pip install torch`

## 📚 Technologies Used

### Backend
- **FastAPI**: Modern Python web framework
- **rank_bm25**: BM25 ranking implementation
- **sentence-transformers**: SBERT embeddings
- **transformers**: DistilBERT model
- **newspaper3k**: Article extraction
- **PyTorch**: Deep learning framework

### Frontend
- **React**: UI framework
- **Vite**: Build tool
- **TailwindCSS**: Styling
- **Framer Motion**: Animations
- **Axios**: HTTP client
- **Lucide React**: Icons

## 👥 Team

- Caleb Duah
- Brian Jin
- Shikshya Shiwakoti
- Ryan Wright

**Course**: CS 548 - Information Retrieval  
**Institution**: Worcester Polytechnic Institute  
**Instructor**: Professor Kyumin Lee

## 📄 License

This project is for educational purposes as part of CS 548.

## 🙏 Acknowledgments

- Currents API for news data
- Hugging Face for transformer models
- Sentence Transformers library
- WPI CS Department
