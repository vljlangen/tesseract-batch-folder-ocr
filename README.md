# Tesseract OCR Script

Simple Python script for batch OCR processing of images and PDFs with Finnish language support.

## Prerequisites

1. **Install Tesseract OCR:**
   ```bash
   # macOS
   brew install tesseract
   brew install tesseract-lang  # For Finnish language support
   
   # Ubuntu/Debian
   sudo apt install tesseract-ocr tesseract-ocr-fin
   
   # Windows
   # Download from: https://github.com/UB-Mannheim/tesseract/wiki
   ```

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Place your files in the `images/` folder:**
   - Supported formats: PNG, JPG, JPEG, BMP, TIFF, TIF, PDF
   - Files are processed in creation date order (oldest first)

2. **Run the script:**
   ```bash
   python simple_tesseract.py
   ```

3. **Results:**
   - Individual files: `results/{filename}_output.txt`
   - Combined output: `results/combined_output.txt`

## Features

- ✅ **Finnish language support** (ä, ö, å characters)
- ✅ **Batch processing** of multiple files
- ✅ **PDF support** (converts pages to images)
- ✅ **Creation date sorting**
- ✅ **Clean output** (pure OCR text)

## Testing

For testing, you can copy `test_page.png` from the `test_material` folder to the `images/` folder. For example:

```bash
cp test_material/test_page.png images/
```

## Notes

- The script uses Finnish language by default for better character recognition
- PDFs are converted to images at 2x resolution for better OCR quality
- All output files are saved in the `results/` folder 