# # from utils.text_cleaner import clean_text
# # from services.extractor import extract_crp, extract_hb, extract_wbc
# # from services.analyzer import get_flag


# # def process_report(text):

# #     cleaned = clean_text(text)

# #     results = {}

# #     # CRP
# #     crp = extract_crp(cleaned)
# #     if crp:
# #         flag, ref = get_flag("CRP", crp)

# #         results["CRP"] = {
# #             "value": crp,
# #             "unit": "mg/L",
# #             "reference_range": f"{ref['normal_min']}-{ref['normal_max']}",
# #             "flag": flag
# #         }

# #     # Hb
# #     hb = extract_hb(cleaned)
# #     if hb:
# #         flag, ref = get_flag("Hemoglobin", hb)

# #         results["Hemoglobin"] = {
# #             "value": hb,
# #             "unit": "g/dL",
# #             "reference_range": f"{ref['normal_min']}-{ref['normal_max']}",
# #             "flag": flag
# #         }

# #     # WBC
# #     wbc = extract_wbc(cleaned)
# #     if wbc:
# #         flag, ref = get_flag("WBC", wbc)

# #         results["WBC"] = {
# #             "value": wbc,
# #             "unit": "/µL",
# #             "reference_range": f"{ref['normal_min']}-{ref['normal_max']}",
# #             "flag": flag
# #         }

# #     return results

# from utils.text_cleaner import clean_text
# from services.extractor import extract_crp, extract_hb, extract_wbc
# from services.llm_extractor import extract_medical_data
# from services.analyzer import get_flag


# def process_report(text):
#     cleaned = clean_text(text)

#     results = {}

#     # ---------- REGEX EXTRACTION ----------
#     hb = extract_hb(cleaned)
#     if hb:
#         flag, ref = get_flag("Hemoglobin", hb)
#         results["Hemoglobin"] = {
#             "value": hb,
#             "unit": "g/dL",
#             "reference_range": f"{ref['normal_min']}-{ref['normal_max']}",
#             "flag": flag
#         }

#     wbc = extract_wbc(cleaned)
#     if wbc:
#         flag, ref = get_flag("WBC", wbc)
#         results["WBC"] = {
#             "value": wbc,
#             "unit": "/µL",
#             "reference_range": f"{ref['normal_min']}-{ref['normal_max']}",
#             "flag": flag
#         }

#     crp = extract_crp(cleaned)
#     if crp:
#         flag, ref = get_flag("CRP", crp)
#         results["CRP"] = {
#             "value": crp,
#             "unit": "mg/L",
#             "reference_range": f"{ref['normal_min']}-{ref['normal_max']}",
#             "flag": flag
#         }

#     # ---------- LLM FALLBACK ----------
#     if not results:
#         print("⚠️ Regex failed → using LLM fallback")
#         llm_data = extract_medical_data(cleaned)
#         return llm_data

#     return {"tests": results}

# from utils.text_cleaner import clean_text
# from services.llm_extractor import extract_medical_data


# def process_report(text):
#     cleaned = clean_text(text)

#     print("\n[PIPELINE] Sending to LLM...\n")

#     result = extract_medical_data(cleaned)

#     if not result or "tests" not in result:
#         print("⚠️ LLM failed")
#         return {"tests": []}

#     # 🔥 Remove garbage tests (post-filtering)
#     filtered_tests = []

#     for t in result["tests"]:
#         value = t.get("value")

#         # skip invalid values
#         if value is None:
#             continue

#         # skip unrealistic values
#         if isinstance(value, (int, float)):
#             if value < 0:
#                 continue

#         filtered_tests.append(t)

#     return {"tests": filtered_tests}

from utils.text_cleaner import clean_text
from services.extractor import extract_common_tests
from services.llm_extractor import extract_missing_tests


def process_report(text):

    cleaned = clean_text(text)

    # STEP 1: FAST REGEX
    regex_results = extract_common_tests(cleaned)

    found_names = [t["test_name"] for t in regex_results]

    # STEP 2: LLM only for missing + complex patterns
    llm_result = extract_missing_tests(cleaned, regex_results)

    llm_tests = llm_result.get("tests", [])

    # STEP 3: MERGE RESULTS
    final_tests = regex_results + llm_tests

    # STEP 4: CLEAN INVALID VALUES
    filtered = []

    for t in final_tests:
        if t.get("value") is None:
            continue
        if isinstance(t["value"], (int, float)) and t["value"] < 0:
            continue

        filtered.append(t)

    return {"tests": filtered}