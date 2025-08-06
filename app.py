from flask import Flask, request, render_template, send_from_directory
import pytesseract
from PIL import Image
import os
import uuid
import re

# Point this to your Tesseract executable path (Windows)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
RESULT_FOLDER = 'results'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)


def clean_japanese_text(text):
    # This regex removes spaces between CJK characters
    return re.sub(r'(?<=[\u4e00-\u9fff\u3040-\u30ff])\s+(?=[\u4e00-\u9fff\u3040-\u30ff])', '', text)


@app.route('/')
def index():
    return render_template('index.html', result="")


@app.route('/upload', methods=['POST'])
def upload():
    if 'image' not in request.files:
        return render_template('index.html', result="No file uploaded.", download_url=None)

    file = request.files['image']
    if file.filename == '':
        return render_template('index.html', result="Empty file name.", download_url=None)

    lang = request.form['direction']  # jpn or jpn_vert
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    try:
        img = Image.open(path)
        text = pytesseract.image_to_string(img, lang=lang)

        # Clean extra spaces between Japanese characters
        text = clean_japanese_text(text)

        # Save result to file
        filename = f"ocr_result_{uuid.uuid4().hex[:8]}.txt"
        result_path = os.path.join(RESULT_FOLDER, filename)
        with open(result_path, "w", encoding="utf-8") as f:
            f.write(text)

        return render_template('index.html', result=text, download_url=f"/download/{filename}")

    except Exception as e:
        # 👇 ADD THIS BLOCK TO HANDLE ERRORS
        return render_template('index.html', result=f"Error: {e}", download_url=None)


@app.route('/download/<filename>')
def download(filename):
    return send_from_directory(RESULT_FOLDER, filename, as_attachment=True)


if __name__ == '__main__':
    app.run(debug=True)
