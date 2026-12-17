"""Собрать из шаблона Django один автономный HTML для GitHub Pages."""
import os
from base64 import b64encode
from pathlib import Path

import django
from django.template.loader import render_to_string

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "cinema.settings")
django.setup()

from films.views import catalog

root = Path(__file__).resolve().parent
assets = root / "films" / "static"
page = render_to_string("films/index.html", {**catalog("all", "light"), "preview": True})
style = (assets / "css/style.css").read_text(encoding="utf-8")
script = (root / "preview.js").read_text(encoding="utf-8")
page = page.replace('<link rel="stylesheet" href="/static/css/style.css">', f"<style>{style}</style>")
page = page.replace('<script defer src="preview.js"></script>', "")
page = page.replace("</body>", f"<script>{script}</script>\n</body>")
for image in (assets / "images").glob("*.svg"):
    data = b64encode(image.read_bytes()).decode("ascii")
    page = page.replace("/static/images/" + image.name, "data:image/svg+xml;base64," + data)

if "/static/" in page or "csrfmiddlewaretoken" in page:
    raise ValueError("Проверьте ресурсы страницы перед публикацией.")

folder = root / "public"
folder.mkdir(exist_ok=True)
(folder / "index.html").write_text(page.strip(), encoding="utf-8")
print(folder / "index.html")
