#!/usr/bin/env python3
"""Inline the logo and the trained model into the app template and write web/index.html."""
import base64
import json
import pathlib

root = pathlib.Path(__file__).resolve().parent.parent
template = (root / "src" / "index.template.html").read_text(encoding="utf-8")
logo = "data:image/png;base64," + base64.b64encode((root / "assets" / "logo-128.png").read_bytes()).decode()
model = json.dumps(json.loads((root / "model" / "prior_model.json").read_text(encoding="utf-8")), separators=(",", ":"))

html = template.replace("__LOGO__", logo).replace("__MODEL__", model)
out = root / "web" / "index.html"
out.write_text(html, encoding="utf-8")
print(f"{out.relative_to(root)} written ({len(html) / 1024:.0f} KB)")
