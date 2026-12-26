# Personal Portfolio Website

A Flask website presenting professional background, education, skills, projects, and selected credentials. Portfolio content is maintained in Python; the site has no database.

## Run locally

~~~powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
~~~

Open http://127.0.0.1:5000.

## Update the site

- Edit biography, education, skills, projects, and public profile links in **content/portfolio.py**.
- Update page structure in **templates/home.html**.
- Adjust presentation in **static/css/site.css**.
- Add images and intentionally public certificates or documents under **static/assets/**.

The public contact area links to email, phone, LinkedIn, and GitHub. The CV, transcript, and recommendation letters linked from the portfolio are intentionally public and are stored under **static/assets/documents/**. Keep unpublished résumé files, private contact details, passwords, API keys, and databases containing personal records out of the repository.

## Deploy to Cloudflare Workers

This portfolio has no request-time backend, so `build_static.py` renders the Flask page into a static site before deployment. The `wrangler.jsonc` file tells Wrangler to publish the generated **dist/** folder as static assets.

For a Workers Builds project, use:

- **Build command:** `python build_static.py`
- **Deploy command:** `npx wrangler deploy`

Workers Builds installs the Python dependencies from **requirements.txt** before the build command runs. Push the build and configuration files to the connected Git branch, then retry the deployment.

## Dependencies

Python packages are listed in **requirements.txt**. Bootstrap and Bootstrap Icons are loaded from jsDelivr when the page is opened.
