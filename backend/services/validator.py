# backend/services/validator.py

def validate_data(data):
    if not data:
        return False

    if "tests" not in data:
        return False

    for test in data["tests"]:
        if "test_name" not in test:
            return False

    return True