from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from articles import Articles
from bm25_ranker import rank_articles
from sbert_reranker import SBERRanker
from ai_detector import AIBertDetector

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Item(BaseModel):
    id: str
    title: str
    source: str
    url: str
    publishedAt: str
    bm25: float
    cosine: float
    aiScore: float
    snippet: str

class SearchResponse(BaseModel):
    items: List[Item]

# Initialize models once at startup (lazy loading to avoid startup delays)
detector = None
reranker = None

def get_detector():
    global detector
    if detector is None:
        detector = AIBertDetector("best_cnn_model.pt")
    return detector

def get_reranker():
    global reranker
    if reranker is None:
        reranker = SBERRanker("all-mpnet-base-v2")
    return reranker

@app.get("/api/search", response_model=SearchResponse)
async def search(
    q: str = Query(...),
    top_k: int = Query(10, alias="top_k"),
    rerank: bool = Query(True),
    model: str = Query("mpnet"),
):
    articles = Articles()
    
    # 1. BM25 ranking
    bm25_ranked = rank_articles(articles, q, pages=2)
    
    if not bm25_ranked:
        return SearchResponse(items=[])
    
    # 2. Get top K
    top_k_results = bm25_ranked[:top_k]
    top_k_urls = [url for url, _ in top_k_results]
    top_k_texts = [articles._url_fulltext_dict[url] for url in top_k_urls]
    bm25_scores = {url: score for url, score in top_k_results}
    
    # 3. Rerank with SBERT
    if rerank:
        sbert_results = get_reranker().rerank(q, top_k_urls, top_k_texts)
    else:
        sbert_results = [(url, text, 0.0) for url, text in zip(top_k_urls, top_k_texts)]
    
    # 4. AI detection and build response
    items = []
    det = get_detector()
    for idx, (url, fulltext, cosine_score) in enumerate(sbert_results):
        ai_prob = det.predict_proba(fulltext)
        
        # Extract snippet (first 200 chars)
        snippet = fulltext[:200] + "..." if len(fulltext) > 200 else fulltext
        
        items.append(Item(
            id=f"article_{idx}",
            title=url.split("/")[-1].replace("-", " ").title()[:100],
            source="News Source",
            url=url,
            publishedAt="2025-10-27",
            bm25=bm25_scores.get(url, 0.0),
            cosine=float(cosine_score),
            aiScore=float(ai_prob),
            snippet=snippet
        ))
    
    return SearchResponse(items=items)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=4000)
