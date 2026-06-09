import os
import json
import requests
from datetime import datetime, timedelta
from vercel_storage import blob # Or your preferred storage for the 7-day archive

NEWS_API_KEY = os.getenv("API_KEY")
CATEGORIES = ["technology", "business", "science", "politics", "programming", "health"]

def handler(request):
    # 1. Fetch from NewsAPI
    master_data = {"date": datetime.now().isoformat(), "articles": []}
    
    for cat in CATEGORIES:
        url = f"https://newsapi.org/v2/top-headlines?category={cat}&country=ng&apiKey={NEWS_API_KEY}"
        res = requests.get(url).json()
        if res.get("status") == "ok":
            for art in res["articles"][:10]: # Top 10 per category
                art["category"] = cat
                master_data["articles"].append(art)

    # 2. Save Snapshot (Rolling 7-day logic)
    filename = f"news_{datetime.now().strftime('%Y-%m-%d')}.json"
    # Logic to upload 'master_data' to your storage/blob here
    
    # 3. Cleanup: Delete snapshots older than 7 days
    # list_blobs() -> delete if created_at < today - 7 days
    
    return {"status": "Master snapshot captured."}