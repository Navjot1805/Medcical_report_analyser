# import fitz
# import pytesseract
# from pdf2image import convert_from_path
# from PIL import Image
# import os

# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
# # ---------------- IMAGE OCR ----------------
# def extract_text_from_image(image_path):
#     image = Image.open(image_path)

#     image = image.convert("L")  # grayscale

#     image = image.resize(
#         (image.width * 2, image.height * 2)
#     )

#     text = pytesseract.image_to_string(image, config="--oem 3 --psm 6")

#     return text.strip()


# # ---------------- DIGITAL PDF ----------------
# def extract_text_doc(pdf_path):
#     text = ""
#     doc = fitz.open(pdf_path)

#     for page in doc:
#         text += page.get_text()

#     return text.strip()


# # ---------------- SCANNED PDF ----------------
# def extract_scanned_pdf(pdf_path):
#     pages = convert_from_path(pdf_path)

#     final_text = ""

#     for p in pages:
#         final_text += pytesseract.image_to_string(p, config="--oem 3 --psm 6")

#     return final_text.strip()


# # ---------------- AUTO DETECTOR ----------------
# def extract_text(file_path):
#     ext = os.path.splitext(file_path)[1].lower()

#     # IMAGE FILES
#     if ext in [".png", ".jpg", ".jpeg"]:
#         return extract_text_from_image(file_path)

#     # PDF FILES
#     elif ext == ".pdf":
#         doc = fitz.open(file_path)

#         # check if digital or scanned
#         sample_text = doc[0].get_text().strip()

#         if len(sample_text) > 50:
#             return extract_text_doc(file_path)
#         else:
#             return extract_scanned_pdf(file_path)

#     else:
#         raise ValueError("Unsupported file type")


import fitz
import pytesseract
from pdf2image import convert_from_path
from PIL import Image
import os

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


# ---------------- IMAGE OCR ----------------
def extract_text_from_image(image_path):
    image = Image.open(image_path)

    image = image.convert("L")
    image = image.resize((image.width * 2, image.height * 2))

    return pytesseract.image_to_string(image, config="--oem 3 --psm 6")


# ---------------- DIGITAL PDF ----------------
def extract_text_doc(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""

    for page in doc:
        text += page.get_text("text") + "\n"

    return text


# ---------------- SCANNED PDF ----------------
def extract_scanned_pdf(pdf_path):
    pages = convert_from_path(pdf_path)
    text = ""

    for p in pages:
        text += pytesseract.image_to_string(p, config="--oem 3 --psm 6") + "\n"

    return text


# ---------------- FINAL FIXED EXTRACTOR ----------------
def extract_text(file_path):
    ext = os.path.splitext(file_path)[1].lower()

    if ext in [".png", ".jpg", ".jpeg"]:
        return extract_text_from_image(file_path)

    elif ext == ".pdf":
        digital_text = extract_text_doc(file_path)
        ocr_text = extract_scanned_pdf(file_path)

        # 🔥 IMPORTANT: merge BOTH always
        combined = digital_text + "\n" + ocr_text

        return combined.strip()

    else:
        raise ValueError("Unsupported file type")