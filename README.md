
# Automate Extraction of Handwritten Text from an Image

**TCS iON Remote Internship RIO-125**
Project developed as part of the **Certified Specialist in Machine Learning and Artificial Intelligence** program from **ICT Academy of Kerala** in association with **Kerala Knowledge Economy Mission (KKEM)**.

---

## Project Overview

A Python OCR pipeline built with **OpenCV** and **Tesseract OCR**, tested on handwritten text images.

Key features:
- Reads an image containing handwritten or printed text.
- Preprocesses it with OpenCV: grayscale conversion, median blur (denoising) and Otsu thresholding.
- Extracts the text with Tesseract OCR (via `pytesseract`).
- Calculates the similarity (%) between the recognised text and the expected text.
- Exports the recognised text as a PDF.

The original image file is never modified.

## Installation

### 1. Clone the repository

```
git clone https://github.com/SHINTADAVIS/ML_AI_Internship.git
cd ML_AI_Internship
```

### 2. Install Python dependencies

```
pip install -r requirements.txt
```

### 3. Install the Tesseract OCR engine

**Ubuntu / Linux**

```
sudo apt install tesseract-ocr
```

**macOS**

```
brew install tesseract
```

**Windows**

1. Download the installer from the [UB Mannheim Tesseract page](https://github.com/UB-Mannheim/tesseract/wiki) and install it.
2. If Tesseract is not on your system PATH, open `src/ocr.py` and set the path to `tesseract.exe` in the line starting with `pytesseract.pytesseract.tesseract_cmd`.

## Usage

Run the script, giving the image, the expected text and the PDF output path. Two test images are included in the `data/` folder:

```
python src/ocr.py --image data/Test_image1.jpeg --truth "HELLO WORLD THIS IS A TEST" --pdf output.pdf
python src/ocr.py --image data/Test_image.png --truth "PRESIDENT KENNEDY TODAY" --pdf output.pdf
```

File names are case-sensitive on Linux and macOS, so use them exactly as written.

Options:
- `--image`: path to the input image
- `--truth`: the correct text, used for the similarity score
- `--pdf`: where to save the PDF of the recognised text
- `--psm`: Tesseract page segmentation mode (default 6; try 7 for a single line of text)

The recognised text and similarity score are printed in the terminal, and a PDF is saved at the path given with `--pdf`.

## Sample Output

| Test image | Expected text | Recognised text | Similarity |
|---|---|---|---|
| `data/Test_image1.jpeg` | HELLO WORLD THIS IS A TEST | HeELLo WORLD THs © A TeéT \| | 83.02% |
| `data/Test_image.png` | PRESIDENT KENNEDY TODAY | PRESENT KENNEDY bottay | 82.61% |

Similarity is the `difflib` ratio after converting both texts to uppercase and normalising whitespace. An earlier version of this project (grayscale only, in a Colab notebook) scored 68% on the second sample.

## Limitations

- Tesseract is designed mainly for printed text, so results on handwriting are limited and depend strongly on the writing and the image quality.
- Results come from a small number of test images and are only indicative.

## Planned Work

- Evaluate on a larger set of handwritten samples.
- Compare Tesseract with a transformer-based model (TrOCR) using similarity and character error rate.



