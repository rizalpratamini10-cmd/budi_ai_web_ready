from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

# Ganti URL ini sesuai dengan yang muncul di KoboldCpp kamu
KOBOLD_API_URL = "https://march-mn-vs-knee.trycloudflare.com/v1/chat/completions"

@app.route("/chat_ai", methods=["POST"])
def chat_ai():
    try:
        user_msg = request.json.get("message")

        payload = {
            "model": "gpt-3.5-turbo",  # Bisa diisi bebas, KoboldCpp tidak validasi nama model
            "messages": [
                {"role": "system", "content": "Kamu adalah asisten AI kampus yang menjawab dalam bahasa Indonesia."},
                {"role": "user", "content": user_msg}
            ]
        }

        response = requests.post(KOBOLD_API_URL, json=payload)
        result = response.json()

        # Ambil isi jawaban pertama
        answer = result.get("choices", [{}])[0].get("message", {}).get("content", "Tidak ada jawaban.")
        return jsonify({"response": answer})

    except Exception as e:
        return jsonify({"error": f"Gagal menghubungi AI: {str(e)}"})

if __name__ == "__main__":
    app.run(port=5000)
