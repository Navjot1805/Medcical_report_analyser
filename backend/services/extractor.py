# import re
# from utils.text_cleaner import safe_float


# def extract_crp(text):
#     match = re.search(r'CRP\s*:?\s*([\d.]+)\s*(mg/L)?', text, re.IGNORECASE)
#     if match:
#         value = safe_float(match.group(1))
#         return value
#     return None


# def extract_hb(text):
#     match = re.search(r'(Hb|Hemoglobin)\s*:?\s*([\d.]+)\s*(g/dL)?', text, re.IGNORECASE)
#     if match:
#         value = safe_float(match.group(2))
#         return value
#     return None


# def extract_wbc(text):
#     match = re.search(r'WBC\s*:?\s*([\d,]+)', text, re.IGNORECASE)
#     if match:
#         value = safe_float(match.group(1).replace(",", ""))
#         return int(value) if value is not None else None
#     return None


# import re
# from utils.text_cleaner import safe_float


# import re
# from utils.text_cleaner import safe_float

# def extract_platelet_data(text):
#     results = []

#     match = re.search(r'platelet count.*?(\d+)', text.lower())
#     if match:
#         value = safe_float(match.group(1))

#         results.append({
#             "test_name": "Platelet Count",
#             "value": value,
#             "unit": "/cumm",
#             "reference_range": None,
#             "status": None
#         })

#     return results

# def extract_hb(text):
#     patterns = [
#         r'(?:haemoglobin|hemoglobin)[^\d]*(\d+\.?\d*)',
#         r'\bhb[^\d]*(\d+\.?\d*)'
#     ]

#     for p in patterns:
#         match = re.search(p, text, re.IGNORECASE)
#         if match:
#             return safe_float(match.group(1))
#     return None


# def extract_wbc(text):
#     match = re.search(r'(?:wbc|white blood cell)[^\d]*(\d+\.?\d*)', text, re.IGNORECASE)
#     return safe_float(match.group(1)) if match else None


# def extract_crp(text):
#     match = re.search(r'crp[^\d]*(\d+\.?\d*)', text, re.IGNORECASE)
#     return safe_float(match.group(1)) if match else None


import re
from utils.text_cleaner import safe_float

def extract_common_tests(text):
    text = text.lower()

    results = []

    patterns = {
        "Hemoglobin": r"(?:hemoglobin|hb)\s*[:\-]?\s*(\d+\.?\d*)",
        "WBC": r"(?:wbc|white blood cell(?: count)?)\s*[:\-]?\s*(\d+\.?\d*)",
        "RBC": r"(?:rbc|red blood cell(?: count)?)\s*[:\-]?\s*(\d+\.?\d*)",
        "Platelet Count": r"(?:platelet count|platelets)\s*[:\-]?\s*(\d+)",
        "CRP": r"(?:crp)\s*[:\-]?\s*(\d+\.?\d*)"
    }

    for test, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            results.append({
                "test_name": test,
                "value": safe_float(match.group(1)),
                "unit": None,
                "reference_range": None,
                "status": None
            })

    return results