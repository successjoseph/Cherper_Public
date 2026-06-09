import os
import google.generativeai as genai
from firebase_admin import firestore, credentials, initialize_app

# Initialize Firebase & Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-pro')

def handler(request):
    user_id = request.args.get("uid")
    # 1. Pull User Settings from Firestore (Keywords, Categories)
    db = firestore.client()
    user_ref = db.collection("user_settings").document(user_id)
    settings = user_ref.get().to_dict()

    # 2. Load today's Master Snapshot
    # master_news = load_latest_blob()

    # 3. Filter by User Preferences
    filtered = [a for a in master_news if a['category'] in settings['categories']]
    # Simple keyword match
    if settings.get('keywords'):
        keys = [k.strip().lower() for k in settings['keywords'].split(',')]
        filtered = [a for a in filtered if any(k in a['title'].lower() for k in keys)]

    # 4. Synthesize Playfully Formal Script
    prompt = f"System: Act as a formal AI assistant named Cherper. Address the user as Associate. \
              Context: {json.dumps(filtered[:5])} \
              Task: Write a briefing script. Keep it sophisticated, brief, and dryly witty."
    
    response = model.generate_content(prompt)
    
    # 5. Save to Firestore (24h lifecycle) & Return
    briefing = {"script": response.text, "data": filtered[:5], "timestamp": firestore.SERVER_TIMESTAMP}
    db.collection("briefings").document(user_id).set(briefing)
    
    return briefing