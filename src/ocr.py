"""OCR pipeline: OpenCV preprocessing + Tesseract, with accuracy check and PDF export.

Usage:
    python ocr_.py --image data/test_image.png \
        --truth "HELLO WORLD THIS IS A TEST" --pdf output.pdf
"""
import argparse
import os
from difflib import SequenceMatcher

import cv2
import pytesseract
from PIL import Image
from fpdf import FPDF

# Windows only; edit to your install path if needed
if os.name == "nt" and os.path.exists(r"D:\tes\tesseract.exe"):
    pytesseract.pytesseract.tesseract_cmd = r"D:\tes\tesseract.exe"
    
def preprocess(img_path):
    """Load an image and prepare it for OCR (the original file is never modified)."""
    img = cv2.imread(img_path)
    if img is None:
        raise FileNotFoundError(f"Could not read image: {img_path}")

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 3)  # light denoising
    # Otsu threshold separates text from background
    _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return binary


def tesseract_ocr(img_path, use_preprocessing=True, psm=6):
    """Run Tesseract. psm=7 treats the image as a single text line, 6 as a block."""
    if use_preprocessing:
        image = Image.fromarray(preprocess(img_path))
    else:
        image = Image.open(img_path)
    text = pytesseract.image_to_string(image, config=f"--psm {psm}")
    return text.strip()


def normalise(text):
    return " ".join(text.upper().split())


def similarity(truth, predicted):
    """Similarity in % (difflib ratio) after normalising case and whitespace."""
    return SequenceMatcher(None, normalise(truth), normalise(predicted)).ratio() * 100


def save_pdf(text, path="output.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    # Core PDF fonts only support Latin-1
    pdf.multi_cell(0, 8, text.encode("latin-1", "replace").decode("latin-1"))
    pdf.output(path)


def main():
    parser = argparse.ArgumentParser(description="Tesseract OCR pipeline")
    parser.add_argument("--image", default="data/Test_image1.jpeg")
    parser.add_argument("--truth", default="HELLO WORLD THIS IS A TEST",
                        help="Ground-truth text for the accuracy check")
    parser.add_argument("--pdf", default="output.pdf")
    parser.add_argument("--psm", type=int, default=6)
    args = parser.parse_args()

    print("OCR started...\n")
    text = tesseract_ocr(args.image, psm=args.psm)
    print("Recognised text:\n", text)
    print(f"Similarity: {similarity(args.truth, text):.2f}%")

    save_pdf(text, args.pdf)
    print(f"\nResult saved as {args.pdf}")


if __name__ == "__main__":
    main()
