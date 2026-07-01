from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)  # Aktifkan CORS agar bisa diakses dari browser

LM_STUDIO_URL = "http://127.0.0.1:1234/v1/chat/completions"

@app.route("/chat_ai", methods=["POST"])
def chat_ai():
    try:
        user_msg = request.json.get("message")
        payload = {
    "model": "gemma-3-4b-it",
    "messages": [
        {
            "role": "system",
            "content": "Kamu adalah asisten kampus pintar bernama Budi AI. Jawablah semua pertanyaan HANYA dalam bahasa Indonesia. Jangan gunakan bahasa Inggris dalam jawaban apa pun."
        },
        {
            "role": "user",
            "content": user_msg
        }
    ]
}
        res = requests.post(LM_STUDIO_URL, json=payload)
        ai_reply = res.json()["choices"][0]["message"]["content"]
        return jsonify({"response": ai_reply})
    except Exception as e:
        return jsonify({"error": f"Gagal menghubungi AI: {str(e)}"})

if __name__ == "__main__":
    app.run(port=5000)

