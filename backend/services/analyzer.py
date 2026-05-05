# from services.medical_knowledge import MEDICAL_REFERENCE_RANGES


# def get_flag(test_name, value):

#     ref = MEDICAL_REFERENCE_RANGES.get(test_name)

#     if not ref:
#         return None, None

#     if value < ref["normal_min"]:
#         return "L", ref

#     elif value > ref["normal_max"]:
#         return "H", ref

#     return "N", ref

from services.medical_knowledge import MEDICAL_REFERENCE_RANGES

def get_flag(test_name, value):
    ref = MEDICAL_REFERENCE_RANGES.get(test_name)

    if not ref or value is None:
        return None

    if value < ref["normal_min"]:
        return "L"

    elif value > ref["normal_max"]:
        return "H"

    return "N"