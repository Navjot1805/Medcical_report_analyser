# import re

# def clean_text(text: str):
#     if not text:
#         return ""

#     # Normalize newlines
#     text = text.replace("\n\n", "\n")
#     text = text.replace("\n", " ")

#     # Remove weird OCR symbols but keep useful ones
#     text = re.sub(r'[^\w\s\.\:\-\[\]\/%<>\+]', ' ', text)

#     # Fix spacing between numbers and letters
#     text = re.sub(r'(\d)([a-zA-Z])', r'\1 \2', text)
#     text = re.sub(r'([a-zA-Z])(\d)', r'\1 \2', text)

#     # Normalize common OCR mistakes
#     text = text.replace("gm/dl", "g/dL")
#     text = text.replace("gm/dL", "g/dL")
#     text = text.replace("cellsfcum", "cells/cumm")
#     text = text.replace("cells/cum", "cells/cumm")

#     # Normalize ranges (e.g., 13.0 - 17.0 → 13-17)
#     text = re.sub(r'(\d+)\s*-\s*(\d+)', r'\1-\2', text)

#     # Collapse multiple spaces
#     text = re.sub(r'\s+', ' ', text)

#     return text.strip()


# def safe_float(value):
#     try:
#         value = str(value).strip()

#         # Extract first valid number (handles messy OCR)
#         match = re.search(r'\d+(\.\d+)?', value)

#         if not match:
#             return None

#         return float(match.group())

#     except:
#         return None


# import re

# def clean_text(text: str):
#     if not text:
#         return ""

#     text = text.replace("\n\n", "\n")
#     text = text.replace("\n", " ")

#     # Remove garbage but keep useful symbols
#     text = re.sub(r'[^\w\s\.\:\-\[\]\/%<>\+]', ' ', text)

#     # Fix spacing
#     text = re.sub(r'(\d)([a-zA-Z])', r'\1 \2', text)
#     text = re.sub(r'([a-zA-Z])(\d)', r'\1 \2', text)

#     # Normalize units
#     text = text.replace("gm/dl", "g/dL")
#     text = text.replace("cellsfcum", "cells/cumm")

#     # Normalize ranges
#     text = re.sub(r'(\d+)\s*-\s*(\d+)', r'\1-\2', text)

#     text = re.sub(r'\s+', ' ', text)

#     return text.strip()




import re

def clean_text(text: str):
    if not text:
        return ""

    # normalize newlines but keep spacing
    text = text.replace("\r", "\n")

    # keep line structure FIRST
    lines = [line.strip() for line in text.split("\n") if line.strip()]

    cleaned_lines = []

    for line in lines:
        # remove junk symbols but keep medical structure
        line = re.sub(r'[^\w\s\.\:\-\+/%]', ' ', line)

        # fix spacing issues
        line = re.sub(r'\s+', ' ', line)

        cleaned_lines.append(line.strip())

    return "\n".join(cleaned_lines)

def safe_float(value):
    try:
        import re
        match = re.search(r'\d+(\.\d+)?', str(value))
        return float(match.group()) if match else None
    except:
        return None