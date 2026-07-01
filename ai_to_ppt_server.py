from flask import Flask, request, jsonify
import requests
from pptx import Presentation
import os

app = Flask(__name__)

# === CONFIGURASI ===
AI_URL = "http://localhost:1234/v1/chat"  # LM Studio
AI_MODEL = "local-ai"  # Optional
OUTPUT_FOLDER = "output_ppt"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# === Fungsi buat panggil AI dari LM Studio ===
def chat_with_ai(prompt):
    headers = {"Content-Type": "application/json"}
    data = {
        "model": AI_MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7
    }
    try:
        response = requests.post(AI_URL, headers=headers, json=data)
        result = response.json()
        return result["choices"][0]["message"]["content"]
    except Exception as e:
        return f"⚠️ Gagal menghubungi AI: {e}"

# === Endpoint: Chat AI untuk tugas kampus ===
@app.route('/chat_ai', methods=['POST'])
def chat_ai():
    user_input = request.json.get("message")
    if not user_input:
        return jsonify({"error": "No message provided"}), 400
    response = chat_with_ai(user_input)
    return jsonify({"response": response})

# === Fungsi untuk buat PPT ===
def buat_ppt(judul, isi_slide):
    prs = Presentation()
    slide_title = prs.slides.add_slide(prs.slide_layouts[0])
    slide_title.shapes.title.text = judul

    for isi in isi_slide:
        slide = prs.slides.add_slide(prs.slide_layouts[1])
        slide.shapes.title.text = isi.get("judul", "Slide")
        slide.placeholders[1].text = isi.get("konten", "")

    file_path = os.path.join(OUTPUT_FOLDER, "output_ai.pptx")
    prs.save(file_path)
    return file_path

# === Endpoint: Buat PPT ===
@app.route('/buat_ppt', methods=['POST'])
def endpoint_buat_ppt():
    data = request.get_json()
    judul = data.get("judul")
    isi = data.get("isi")

    if not judul or not isi:
        return jsonify({"error": "Judul dan isi harus diisi!"}), 400

    try:
        file_path = buat_ppt(judul, isi)
        return jsonify({"message": "✅ PPT berhasil dibuat", "file_path": file_path})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# === Jalankan server ===
if __name__ == '__main__':
    app.run(debug=True, port=5000)
