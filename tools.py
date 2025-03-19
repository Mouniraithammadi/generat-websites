import json
import os 
import uuid




def get_templates():
    rows = []
    for path in os.listdir("templates_config"):
        rows.append(json.load(open(f"templates_config/{path}","r")))
    return rows

def generate_id():
    return str(uuid.uuid4())

def save_template(id_, html):
    path = f"deploy/{id_}.html"
    with open("templates/"+path , "w")as  f:
        f.write(html)
    return path

button_html = lambda id_ :"""

  <style>
    /* Floating button styling */
    .floating-button {
      position: fixed;
      top: 20px;
      right: 20px;
      padding: 12px 24px;
      font-size: 16px;
      font-weight: bold;
      color: #fff;
      background-color: #007BFF;
      border: none;
      border-radius: 50px;
      box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
      cursor: pointer;
      transition: background-color 0.3s ease, transform 0.3s ease;
      z-index: 1000;
    }

    /* Hover effect */
    .floating-button:hover {
      background-color: #0056b3;
      transform: translateY(-2px);
      box-shadow: 0 6px 8px rgba(0, 0, 0, 0.15);
    }

    /* Active effect */
    .floating-button:active {
      transform: translateY(0);
      box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
  </style>
  <button class="floating-button" onclick="window.location.href='/deploy/"""+id_+"""'">
    Deploy
  </button>

"""