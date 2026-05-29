from pathlib import Path
import markdown
import shutil

CONTENT_DIR = Path("content")
OUTPUT_DIR = Path("docs")
TEMPLATE_PATH = Path("templates/page.html")

STATIC_DIR = Path("static")
OUTPUT_STATIC_DIR = OUTPUT_DIR / "static"

TEMPLATE = TEMPLATE_PATH.read_text()

if OUTPUT_DIR.exists():
    shutil.rmtree(OUTPUT_DIR)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

if STATIC_DIR.exists():
    shutil.copytree(STATIC_DIR, OUTPUT_STATIC_DIR)

for md_file in CONTENT_DIR.rglob("*.md"):
    rel = md_file.relative_to(CONTENT_DIR)

    if md_file.name == "index.md":
        output_dir = OUTPUT_DIR / rel.parent
    else:
        output_dir = OUTPUT_DIR / rel.with_suffix("")

    output_dir.mkdir(parents=True, exist_ok=True)

    md_text = md_file.read_text(encoding="utf-8")

    html_content = markdown.markdown(
        md_text,
        extensions=["fenced_code", "tables"]
    )

    html = TEMPLATE.replace("{{ content }}", html_content)
    html = html.replace("{{ title }}", md_file.stem)

    (output_dir / "index.html").write_text(
        html,
        encoding="utf-8"
    )

print("Site generated in ./docs")
