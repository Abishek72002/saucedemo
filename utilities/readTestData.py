import json
import os


def get_test_data(file_name):
    file_path = os.path.join(os.path.dirname(__file__), "..", "test_data", file_name)
    with open(file_path, "r") as f:
        data = json.load(f)
    return data