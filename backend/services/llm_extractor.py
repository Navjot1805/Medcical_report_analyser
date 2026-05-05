# # # backend/services/llm_extractor.py

# # import json
# # from groq import Groq

# # client = Groq(api_key="YOUR_API_KEY")

# # def extract_medical_data(report_text):
# #     prompt = f"""
# # You are a medical data extraction system.

# # Extract ALL lab test values from the report.

# # IMPORTANT:
# # - Output ONLY valid JSON
# # - Do NOT return empty JSON
# # - If no tests found, return: {{ "patient_info": {{}}, "tests": [] }}
# # - Always include "tests" key

# # Each test must include:
# # - test_name
# # - value (number)
# # - unit
# # - reference_range
# # - status (low/normal/high/null)

# # Example:
# # Input:
# # Hemoglobin 10 g/dL (12-16)

# # Output:
# # {{
# #   "patient_info": {{
# #     "name": null,
# #     "age": null,
# #     "gender": null
# #   }},
# #   "tests": [
# #     {{
# #       "test_name": "Hemoglobin",
# #       "value": 10,
# #       "unit": "g/dL",
# #       "reference_range": "12-16",
# #       "status": "low"
# #     }}
# #   ]
# # }}

# # Report:
# # \"\"\"{report_text}\"\"\"
# # """ 

# #     response = client.chat.completions.create(
# #         model="llama3-70b-8192",
# #         messages=[{"role": "user", "content": prompt}],
# #         temperature=0
# #     )

# #     output = response.choices[0].message.content

# #     try:
# #         return json.loads(output)
# #     except:
# #         return None


# import json
# from groq import Groq

# client = Groq(api_key="YOUR_API_KEY")


# def extract_medical_data(report_text):
#     prompt = f"""
# Extract lab test values from this report.

# Return ONLY JSON:
# {{
#   "tests": [
#     {{
#       "test_name": "",
#       "value": number,
#       "unit": "",
#       "reference_range": "",
#       "status": ""
#     }}
#   ]
# }}

# Report:
# \"\"\"{report_text}\"\"\"
# """

#     response = client.chat.completions.create(
#         model="mixtral-8x7b-32768",
#         messages=[{"role": "user", "content": prompt}],
#         temperature=0
#     )

#     try:
#         return json.loads(response.choices[0].message.content)
#     except:
#         return {"tests": []}


# import json
# from groq import Groq
# from dotenv import load_dotenv
# import os

# api_key = os.getenv("GROQ_API")

# client = Groq(api_key=api_key)


# def extract_medical_data(report_text):
#     prompt = f"""
# You are an expert medical lab report parser.

# Your job:
# Extract ALL lab test results from the report, even if formatting is messy.

# STRICT RULES:
# - Return ONLY valid JSON
# - DO NOT return empty object
# - If nothing found → return: {{ "tests": [] }}

# Output format:
# {{
#   "tests": [
#     {{
#       "test_name": "string",
#       "value": number,
#       "unit": "string or null",
#       "reference_range": "string or null",
#       "status": "low | normal | high | null"
#     }}
#   ]
# }}

# Instructions:
# - Ignore garbage text
# - Focus only on lab test rows
# - Detect patterns like:
#   "Hemoglobin 9.1 g/dL 13-17"
#   "WBC 4500 /µL 4000-11000"
# - If unsure → still include test but set missing fields to null
# - Do NOT hallucinate values
# - Do NOT extract unrelated numbers (time, ID, etc.)

# Report:
# \"\"\"{report_text}\"\"\"
# """

#     response = client.chat.completions.create(
#         model="mixtral-8x7b-32768",  # better than llama for this
#         messages=[{"role": "user", "content": prompt}],
#         temperature=0
#     )

#     output = response.choices[0].message.content

#     try:
#         return json.loads(output)
#     except:
#         return {"tests": []}

# import json
# from groq import Groq
# from dotenv import load_dotenv
# import os

# load_dotenv()

# def extract_medical_data(report_text):
#     api_key = os.getenv("GROQ_API_KEY")

#     if not api_key:
#         raise ValueError("❌ GROQ_API_KEY not found. Check your .env file")

#     client = Groq(api_key=api_key)

#     prompt = f"""
# You are an expert medical lab report parser.

# Extract ALL lab test results from the report.

# STRICT RULES:
# - Return ONLY valid JSON
# - If nothing found → return: {{ "tests": [] }}

# Output format:
# {{
#   "tests": [
#     {{
#       "test_name": "string",
#       "value": number,
#       "unit": "string or null",
#       "reference_range": "string or null",
#       "status": "low | normal | high | null"
#     }}
#   ]
# }}

# Report:
# \"\"\"{report_text}\"\"\"
# """

#     try:
#         response = client.chat.completions.create(
#             model="llama-3.1-8b-instant",
#             messages=[{"role": "user", "content": prompt}],
#             temperature=0
#         )

#         output = response.choices[0].message.content.strip()

#         # clean markdown
#         if "```" in output:
#             output = output.replace("```json", "").replace("```", "").strip()

#         return json.loads(output)

#     except Exception as e:
#         print("❌ LLM ERROR:", str(e))
#         return {"tests": []}

import json
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

def extract_missing_tests(report_text, already_found_tests):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("Missing GROQ_API_KEY")

    client = Groq(api_key=api_key)

    prompt = f"""
You are a medical lab parser.

ONLY extract missing lab tests.

DO NOT extract:
{[t['test_name'] for t in already_found_tests]}

Return JSON:
{{
  "tests": [
    {{
      "test_name": "",
      "value": 0,
      "unit": "",
      "reference_range": "",
      "status": ""
    }}
  ]
}}

Text:
{report_text[:3000]}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    output = response.choices[0].message.content

    output = output.replace("```json", "").replace("```", "")

    try:
        return json.loads(output)
    except:
        return {"tests": []}