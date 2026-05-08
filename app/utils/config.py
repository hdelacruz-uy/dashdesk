import json
import os

CONFIG_FILE = "app/utils/config.json"

DEFAULT_CONFIG = {
    "theme": "dark"
}
def load_config():
    if not os.path.exists(CONFIG_FILE):
        return DEFAULT_CONFIG

    with open(CONFIG_FILE, "r") as f:
        return json.load(f)

def save_config(data):
    with open(CONFIG_FILE, "w") as f:
        json.dump(data, f, indent=4)