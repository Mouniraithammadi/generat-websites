import json
import os 




def get_templates():
    rows = []
    for path in os.listdir("templates_config"):
        rows.append(json.load(open(f"templates_config/{path}","r")))
    return rows