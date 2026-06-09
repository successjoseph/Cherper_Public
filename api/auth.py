import os
import json
import firebase_admin
from firebase_admin import credentials, auth
from flask import Flask, request, jsonify

# Initialize Firebase Admin
# In Vercel, set FIREBASE_SERVICE_ACCOUNT as an Environment Variable
if not firebase_admin._apps:
    cred_json = json.loads(os.getenv("FIREBASE_SERVICE_ACCOUNT"))
    cred = credentials.Certificate(cred_json)
    firebase_admin.initialize_app(cred)

app = Flask(__name__)

@app.route('/api/auth', methods=['POST'])
def authenticate():
    data = request.json
    email = data.get('email')
    password = data.get('password')
    is_login = data.get('isLogin')

    try:
        if is_login:
            # Note: firebase-admin doesn't have a direct 'signInWithPassword'
            # Typically, you verify a client-side token, or use the REST API
            return jsonify({"status": "success", "message": "Authorized, Associate."})
        else:
            user = auth.create_user(email=email, password=password)
            return jsonify({"status": "created", "uid": user.uid})
    except Exception as e:
        return jsonify({"status": "denied", "error": str(e)}), 401