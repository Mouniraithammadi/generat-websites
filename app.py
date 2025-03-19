from flask import Flask, render_template, request , send_from_directory , render_template_string , redirect
import json 
from tools import *
app = Flask(__name__)


forms_data = {}
# Home page to choose a template
@app.route('/')
def home():
    templates = get_templates()
    return render_template("templates.html" , templates=templates)

@app.route('/<deployed_id>')
def home_deployed(deployed_id):
    return render_template(f"deploy/{deployed_id}.html")




@app.route("/template/<temp>" , methods=["POST"])
def template(temp):
    form_data = request.form
    id_ = generate_id()
    forms_data[id_] = {"template" : temp , "form" : form_data}
    return render_template(f"template/{temp}.html" , **form_data ,deploy_button = str(button_html(id_)))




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

@app.route('/deploy/<form_id>')
def deploy_template(form_id):
    deploy_data = forms_data[form_id]
    temp = deploy_data["template"]
    form = deploy_data["form"]
    deploy_html = render_template(f"template/{temp}.html", **form)
    save_template(form_id ,  deploy_html)
    return redirect(f"/{form_id}")
if __name__ == '__main__':
    app.run(port=5000, debug=True)