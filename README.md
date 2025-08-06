# Japanese OCR Web App

A simple Flask web application for performing Optical Character Recognition (OCR) on Japanese images using Tesseract.

## Features
- Upload an image containing Japanese text
- Select text direction: horizontal or vertical
- Extracts and cleans Japanese text using Tesseract OCR
- Download OCR results as a text file

## Requirements
- Python 3.7+
- Tesseract-OCR (with Japanese language data)
- pip packages: Flask, pytesseract, Pillow

## Installation

1. **Install Tesseract-OCR**
   - Download and install from [here](https://github.com/tesseract-ocr/tesseract)
   - Make sure Japanese language data is installed (usually `jpn.traineddata`)
   - On Windows, default path: `C:\Program Files\Tesseract-OCR\tesseract.exe`

2. **Clone this repository**
   ```sh
   git clone https://github.com/Melzkaizer/Japanese_OCR.git
   cd Japanese_OCR-Trial
   ```

3. **Install Python dependencies**
   ```sh
   pip install flask pytesseract pillow
   ```

## Usage

1. **Start the Flask server**
   ```sh
   python app.py
   ```

2. **Open your browser and go to** `http://localhost:5000`

3. **Upload an image**
   - Select an image file containing Japanese text
   - Choose text direction (horizontal or vertical)
   - Click "Upload and OCR"
   - View and download the OCR result

## File Structure
```
app.py            # Main Flask application
index.html        # Jinja2 template for the web interface
uploads/          # Uploaded images
results/          # OCR result text files
```

## Notes
- The `index.html` file should be placed in a `templates` folder for Flask to render it correctly.
- Update the Tesseract executable path in `app.py` if needed.
- For best results, use high-quality images with clear Japanese text.

## License
MIT
