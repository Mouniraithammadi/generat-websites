# Template-Based Website Generator

Pick a design, fill in its fields, and preview the generated page. This Flask app pairs HTML templates with JSON definitions so each design can request its own content.

## Local setup

```bash
git clone https://github.com/Mouniraithammadi/generat-websites.git
cd generat-websites
python -m pip install -r requirments.txt
python app.py
```

## Follow a template through the app

Compare [the café template](templates/template/antique-cafe.html) with [its field definitions](templates_config/antique-cafe.json). The `/fill/<temp>` route renders the form and `POST /template/<temp>` handles submission. Check the preview before using the deployment route.

## Project Structure

```
project/
├── _pycache_/
├── .idea/
├── images/              # Stores image assets
├── static/              # Static files for antique-cafe template
├── TEMP/                # Contains the Finter template and deployed sites
│   ├── css/
│   ├── fonts/
│   ├── images/
│   ├── js/
│   ├── about.html       # Template pages
│   ├── contact.html
│   ├── index.html
│   ├── service.html
│   ├── team.html
│   └── templates/
│       ├── deploy/      # Deployed template instances
│       └── template/    # Available templates
│           ├── antique-cafe.html
│           ├── professional-resume.html
│       ├── deploy_button.html
│       ├── fill_template_info.html
│       └── templates.html
├── templates_config/  # Configuration files for templates
│       ├── antique-cafe.json
│       └── professional-resume.json
├── venv/
├── .gitignore
├── app.py               # Main Flask application
├── deploy.py            # Deployment utilities
├── tools.py
└── README.md
```

## Core Files

### app.py

This is the main Flask application that handles all routes and application logic.

### tools.py

Contains utility functions for template management, ID generation, and HTML rendering.

## Template Configuration

Each template has a JSON configuration file in the `templates_config/` directory that defines the parameters required for customization.

Example configuration structure:
```json
{
    "name": "antique-cafe",
    "description": "A parallax HTML5 template for a cafe with good responsiveness.",
    "link": "/fill/antique-cafe",
    "args": [
        {"name": "title", "has_childs": false},
        {"name": "tagline", "has_childs": false},
        {"name": "intro_description", "has_childs": false},
        {"name": "menu_title", "has_childs": false},
        {"name": "menu_items", "has_childs": true, "childs": [
            {"name": "name", "has_childs": false},
            {"name": "price_small", "has_childs": false},
            {"name": "price_large", "has_childs": false},
            {"name": "image", "has_childs": false}]},

        {"name": "about_title", "has_childs": false},
        {"name": "about_description", "has_childs": false},
        {"name": "contact_title", "has_childs": false},
        {"name": "contact_description", "has_childs": false},
        {"name": "contact_email", "has_childs": false},
        {"name": "contact_phone", "has_childs": false},
        {"name": "footer_copyright", "has_childs": false},
        {"name": "footer_design_credit", "has_childs": false}
    ],
    "image": "media/antique-cafe.png"
}
```

## Workflow

### 1. Template Selection

**URL: /**

The user starts at the home page, which displays all available templates. The templates are loaded from the `templates_config/` directory using the `get_templates()` function.

```python
@app.route('/')
def home():
    templates = get_templates()
    return render_template("templates.html", templates=templates)
```

The `get_templates()` function scans the directory and loads configuration data for each template:

```python
def get_templates():
    rows = []
    for path in os.listdir("templates_config"):
        rows.append(json.load(open(f"templates_config/{path}","r")))
    return rows
```

### 2. Template Configuration

**URL: /fill/<template_id>**

After selecting a template, the user is directed to a form page where they can input the required parameters for the selected template.

```python
@app.route('/fill/<temp>')
def fill(temp):
    conf = json.load(open(f"templates_config/{temp}.json", "r"))
    fields = conf["args"]
    return render_template("fill_template_info.html", fields=fields, template_id=temp)
```

The form is dynamically generated based on the template's configuration file, which specifies the fields needed to customize the template.

### 3. Template Preview

**URL: /template/<template_id>**

When the user submits the form, the application processes the form data and renders a preview of the template with the provided information.

```python
@app.route("/template/<temp>", methods=["POST"])
def template(temp):
    form_data = request.form.to_dict(flat=False)
    processed_data = {}

    # Process form data to handle dynamic items
    for key, value in form_data.items():
        if '[' in key and ']' in key:
            field_name, index, child_name = key.split('[')[0], int(key.split('[')[1].split(']')[0]), key.split('[')[2].rstrip(']')
            if field_name not in processed_data:
                processed_data[field_name] = []
            if len(processed_data[field_name]) <= index:
                processed_data[field_name].append({})
            processed_data[field_name][index][child_name] = value[0]
        else:
            processed_data[key] = value[0]

    id_ = generate_id()
    forms_data[id_] = {"template": temp, "form": processed_data}
    return render_template(f"template/{temp}.html", **processed_data, deploy_button=str(button_html(id_)))
```

The preview includes a floating "Deploy" button that allows the user to deploy the template if they are satisfied with it.

### 4. Template Deployment

**URL: /deploy/<form_id>**

When the user clicks the "Deploy" button, the application processes the final template with the user's data and saves it with a unique ID.

```python
@app.route('/deploy/<form_id>')
def deploy_template(form_id):
    deploy_data = forms_data[form_id]
    temp = deploy_data["template"]
    form = deploy_data["form"]
    deploy_html = render_template(f"template/{temp}.html", **form)
    save_template(form_id, deploy_html)
    return redirect(f"/{form_id}")
```

The `save_template()` function writes the rendered HTML to a file in the `templates/deploy/` directory:

```python
def save_template(id_, html):
    path = f"deploy/{id_}.html"
    with open("templates/"+path, "w") as f:
        f.write(html)
    return path
```

### 5. Accessing Deployed Template

**URL: /<deployed_id>**

After deployment, the user is redirected to a unique URL for their deployed template.

```python
@app.route('/<deployed_id>')
def home_deployed(deployed_id):
    return render_template(f"deploy/{deployed_id}.html")
```

## Key Utilities

### UUID Generation

The application generates unique identifiers for each deployed template using UUID:

```python
def generate_id():
    return str(uuid.uuid4())
```

### Deploy Button HTML

The application adds a floating "Deploy" button to template previews:

```python
button_html = lambda id_ :"""
  <style>
    /* Floating button styling */
    .floating-button {
      position: fixed;
      top: 20px;
      right: 20px;
      padding: 12px 24px;
      /* Additional styling... */
    }
  </style>
  <button class="floating-button" onclick="window.location.href='/deploy/"""+id_+"""'">
    Deploy
  </button>
"""
```

### Media Serving

The application serves media files from the `images/` directory:

```python
@app.route('/media/<path:filename>')
def media(filename):
    return send_from_directory('images', filename)
```

## Advanced Features

### Dynamic Form Items

The application supports dynamic form items, allowing templates to include arrays of objects (e.g., multiple team members, portfolio items, etc.). The processing logic handles form field names with array notation like `field_name[index][property]`.

## Running the Application

The Flask application runs on port 80 and is accessible from any host:

```python
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=80)
```

## Dependencies

The application requires the following dependencies:
- Flask
- Python standard libraries: json, os, uuid

These dependencies are listed in the requirements.txt file.

---

**Topics** · [python](https://github.com/topics/python) · [flask](https://github.com/topics/flask) · [jinja2](https://github.com/topics/jinja2) · [website-generator](https://github.com/topics/website-generator) · [html](https://github.com/topics/html)
