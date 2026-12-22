#!/usr/bin/env python3
"""Build the site: inline the logo and trained model into the app, and copy the landing page.

web/index.html      landing page (from src/landing.html)
web/app/index.html  the app (from src/index.template.html)
"""
import base64
import json
import pathlib
import shutil

root = pathlib.Path(__file__).resolve().parent.parent
template = (root / "src" / "index.template.html").read_text(encoding="utf-8")
logo = "data:image/png;base64," + base64.b64encode((root / "assets" / "logo-128.png").read_bytes()).decode()
model = json.dumps(json.loads((root / "model" / "prior_model.json").read_text(encoding="utf-8")), separators=(",", ":"))

app = root / "web" / "app" / "index.html"
app.parent.mkdir(parents=True, exist_ok=True)
app.write_text(template.replace("__LOGO__", logo).replace("__MODEL__", model), encoding="utf-8")
shutil.copyfile(root / "src" / "landing.html", root / "web" / "index.html")
print(f"{app.relative_to(root)} written ({app.stat().st_size / 1024:.0f} KB), web/index.html copied")
