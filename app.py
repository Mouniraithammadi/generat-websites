from flask import Flask, render_template, request , send_from_directory
import json 
from tools import *
app = Flask(__name__)

# Home page to choose a template
@app.route('/')
def home():
    templates = get_templates()
    return render_template("templates.html" , templates=templates)




@app.route("/template/<temp>" , methods=["POST"])
def template(temp):
    form_data = request.form
    return render_template(f"template/{temp}.html" , **form_data)




# Input page to collect user information
@app.route('/fill/<temp>' )
def fill(temp):
    conf = json.load(open(f"templates_config/{temp}.json", "r"))
    fields = [{"name" : row["name"] } for row in conf["args"]]
    return render_template(f"fill_template_info.html" , fields = fields , template_id=temp)




# write a route for media images dir
@app.route('/media/<path:filename>')
def media(filename):
    return send_from_directory('images', filename)



if __name__ == '__main__':
    app.run(port=5000, debug=True)