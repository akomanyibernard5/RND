"""Quick test script to verify the API works"""
import requests

def test_api():
    url = "http://127.0.0.1:4000/api/search"
    params = {
        "q": "technology",
        "top_k": 3,
        "rerank": True,
        "model": "mpnet"
    }
    
    print("Testing API endpoint...")
    print(f"URL: {url}")
    print(f"Params: {params}\n")
    
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
        
        print(f"✅ Success! Got {len(data['items'])} results\n")
        
        for i, item in enumerate(data['items'], 1):
            print(f"{i}. {item['title']}")
            print(f"   URL: {item['url']}")
            print(f"   BM25: {item['bm25']:.2f}, Cosine: {item['cosine']:.2f}, AI: {item['aiScore']:.2f}")
            print(f"   Snippet: {item['snippet'][:80]}...\n")
            
    except requests.exceptions.ConnectionError:
        print("❌ Error: Cannot connect to backend. Is it running on port 4000?")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_api()
