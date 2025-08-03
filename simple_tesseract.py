#!/usr/bin/env python3
"""
Simple Tesseract OCR script with PDF support
"""

import pytesseract
from PIL import Image
import fitz  # PyMuPDF for PDF processing
import io

def extract_text(image_path, lang='fin'):
    """Extract text from image using Tesseract OCR"""
    try:
        # Open the image
        image = Image.open(image_path)
        
        # Extract text using Tesseract with Finnish language
        text = pytesseract.image_to_string(image, lang=lang)
        
        return text.strip()
        
    except Exception as e:
        print(f"Error: {e}")
        return None

def extract_text_from_pdf(pdf_path, lang='fin'):
    """Extract text from PDF using Tesseract OCR"""
    try:
        # Open the PDF
        pdf_document = fitz.open(pdf_path)
        all_text = []
        
        print(f"    📄 PDF has {len(pdf_document)} pages")
        
        for page_num in range(len(pdf_document)):
            # Get the page
            page = pdf_document[page_num]
            
            # Convert page to image
            mat = fitz.Matrix(2.0, 2.0)  # Scale factor for better quality
            pix = page.get_pixmap(matrix=mat)
            
            # Convert to PIL Image
            img_data = pix.tobytes("png")
            image = Image.open(io.BytesIO(img_data))
            
            # Extract text from this page
            text = pytesseract.image_to_string(image, lang=lang)
            
            if text.strip():
                all_text.append(text.strip())
        
        pdf_document.close()
        return "\n\n".join(all_text)
        
    except Exception as e:
        print(f"Error processing PDF: {e}")
        return None

if __name__ == "__main__":
    import os
    import glob
    from datetime import datetime
    
    # Get all image and PDF files from images folder
    image_extensions = ['*.png', '*.jpg', '*.jpeg', '*.bmp', '*.tiff', '*.tif']
    pdf_extensions = ['*.pdf']
    all_files = []
    
    for ext in image_extensions:
        all_files.extend(glob.glob(f"images/{ext}"))
        all_files.extend(glob.glob(f"images/{ext.upper()}"))
    
    for ext in pdf_extensions:
        all_files.extend(glob.glob(f"images/{ext}"))
        all_files.extend(glob.glob(f"images/{ext.upper()}"))
    
    if not all_files:
        print("❌ No image or PDF files found in images folder")
        exit(1)
    
    # Sort files by creation date (oldest first)
    all_files.sort(key=lambda x: os.path.getctime(x))
    
    print("🔍 Tesseract OCR Batch Processing")
    print("=" * 50)
    print(f"🌍 Using Finnish language for better character recognition")
    print(f"📁 Found {len(all_files)} files (images and PDFs)")
    print("📅 Processing in creation date order (oldest first)")
    print("=" * 50)
    
    all_results = []
    
    for i, file_path in enumerate(all_files, 1):
        filename = os.path.basename(file_path)
        created_date = datetime.fromtimestamp(os.path.getctime(file_path)).strftime('%Y-%m-%d %H:%M:%S')
        
        print(f"\n📄 [{i}/{len(all_files)}] Processing: {filename}")
        print(f"📅 Created: {created_date}")
        
        # Check if it's a PDF or image file
        if filename.lower().endswith('.pdf'):
            print("📄 Processing as PDF...")
            text = extract_text_from_pdf(file_path, lang='fin')
        else:
            print("🖼️ Processing as image...")
            text = extract_text(file_path, lang='fin')
        
        if text:
            print("✅ Text extracted successfully!")
            
            # Save individual result
            output_filename = f"results/{os.path.splitext(filename)[0]}_output.txt"
            with open(output_filename, "w", encoding="utf-8") as f:
                f.write(text)
            print(f"💾 Saved to: {output_filename}")
            
            # Add to combined results
            all_results.append(text)
            all_results.append("\n\n")
        else:
            print("❌ Failed to extract text")
            all_results.append("❌ FAILED TO EXTRACT TEXT\n\n")
    
    # Save combined results
    combined_output = "".join(all_results)
    with open("results/combined_output.txt", "w", encoding="utf-8") as f:
        f.write(combined_output)
    
    print(f"\n🎉 Batch processing complete!")
    print(f"📊 Processed {len(all_files)} files")
    print(f"💾 Combined results saved to: results/combined_output.txt")
