import json
import os



def read_data(filename):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, '..', 'data')
    path = os.path.join(data_dir, f"{filename}.json")
    with open(path, "r") as f:
        return json.load(f)

def write_data(filename, data):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, '..', 'data')
    path = os.path.join(data_dir, f"{filename}.json")
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
