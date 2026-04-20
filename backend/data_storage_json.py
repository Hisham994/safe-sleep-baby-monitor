import json

def save_to_json(data):
    with open("alerts.json", "w") as f:
        json.dump(data, f)
        
def load_from_json():
    try:
        with open("alerts.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []  # if the file doesn't exist, return an empty list