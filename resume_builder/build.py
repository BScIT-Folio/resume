"""Build the resume: python build.py

Writes the PDF (printed by Edge or Chrome), then one self-contained HTML page
with the photo, fonts, PDF and Word resume embedded. Standard library only.
"""
import base64
import os
import shutil
import subprocess
import tempfile
import time
from html import escape
from pathlib import Path

import resume_data as data
from styles import CSS

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "index.html"
FILE_NAME = "Mr Karabo Nhlamulo Magongwa Resume"
PDF = HERE.parent / f"{FILE_NAME}.pdf"
WORD = HERE / "assets" / "resume.docx"
PHOTO = HERE / "assets" / "photo.jpg"
FULL_NAME = f"{data.TITLE_PREFIX} {data.FIRST_NAMES} {data.LAST_NAME}"

# family, CSS weight (a range for the variable font), file
FONTS = [
    ("Lato", "400", "lato-400.woff2"),
    ("Lato", "700", "lato-700.woff2"),
    ("Montserrat", "500 800", "montserrat-variable.woff2"),
]

ICONS = {
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
    "chat": '<path d="M21 11.5a8.4 8.4 0 0 1-12.3 7.4L3 21l2.1-5.7A8.4 8.4 0 1 1 21 11.5z"/>',
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 '
             '1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 '
             '1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 '
             '2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "pin": '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/>'
           '<circle cx="12" cy="10" r="3"/>',
    "link": '<path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/>'
            '<path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/>',
}

# The button downloads both files. They are embedded, so it works offline too.
DOWNLOAD_SCRIPT = ("document.querySelectorAll('[data-file]')"
                   ".forEach((a, i) => setTimeout(() => a.click(), i * 800))")


def data_uri(path, mime):
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def link(text, url):
    external = ' target="_blank" rel="noopener"' if url.startswith("http") else ""
    return f'<a href="{escape(url)}"{external}>{escape(text)}</a>'


def icon(name):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


def bullets(items):
    return '<ul class="bullets">' + "".join(f"<li>{escape(i)}</li>" for i in items) + "</ul>"


def stack(pair):
    label, value = pair
    return f'<p class="stack"><b>{escape(label)}</b> - {escape(value)}</p>'


def section(title, body):
    return f"<section>\n<h2>{escape(title)}</h2>\n{body}\n</section>\n"


def dated_row(content, dates):
    return f'<div class="row">{content}<span class="date">{escape(dates)}</span></div>'


def sub_heading(text):
    return f'<p class="sub">{escape(text)}</p>'


def project(item):
    links = " · ".join(link(text, url) for text, url in item["links"])
    return (f'<div class="item"><h4>{escape(item["name"])}</h4><p>{escape(item["text"])}</p>'
            f'{stack(item["stack"])}<p class="links">{links}</p></div>')


def job(item):
    intro = ""
    if item["intro"]:
        intro = f'<p>{escape(item["intro"])}</p><p class="label">Key responsibilities:</p>'
    return (f'<article class="entry"><h3>{escape(item["role"])}</h3>'
            f'{dated_row(sub_heading(item["company"]), item["dates"])}{intro}'
            f'{bullets(item["duties"])}{stack(item["stack"])}</article>')


def school(item):
    award = sub_heading(item["award"]) if item["award"] else ""
    title = f'<h3>{escape(item["school"])}</h3>'
    projects = ""
    if item["projects"]:
        projects = ('<p class="label">University Projects</p>'
                    + "".join(project(p) for p in item["projects"]))
    return (f'<article class="entry">{dated_row(title, item["dates"])}'
            f"{award}{projects}</article>")


def header():
    return (f'<header class="head"><h1><span class="prefix">{escape(data.TITLE_PREFIX)}</span> '
            f'{escape(data.FIRST_NAMES)} <span class="last">{escape(data.LAST_NAME)}</span></h1>'
            f'<p class="role">{escape(data.ROLE)}</p>'
            f'<p class="qual">{escape(data.QUALIFICATION)} · {escape(data.DOCUMENT_TYPE)}</p>'
            "</header>\n")


def sidebar():
    rows = ""
    for icon_name, label, text, url in data.CONTACT:
        value = link(text, url) if url else escape(text)
        rows += f'<li>{icon(icon_name)}<span><span class="sr">{label}: </span>{value}</span></li>'
    quick = " | ".join(link(text, url) for text, url in data.QUICK_LINKS)
    rows += f'<li>{icon("link")}<span>{quick}</span></li>'
    tech = "".join(f'<div class="group"><h3>{escape(name)}</h3><p>{escape(value)}</p></div>'
                   for name, value in data.TECHNOLOGIES)
    certs = "".join(f'<div class="group"><h3>{escape(name)}</h3>{bullets(items)}</div>'
                    for name, items in data.CERTIFICATIONS)
    photo = (f'<img class="avatar" src="{data_uri(PHOTO, "image/jpeg")}" width="168" '
             f'height="168" alt="{escape(FULL_NAME)}">')
    return (f'<aside class="sidebar">{photo}\n'
            + section("Contact", f'<ul class="contact">{rows}</ul>')
            + section("Technologies", tech)
            + section("Corporate / Online Certifications", certs)
            + "</aside>\n")


def main_column():
    skills = "".join(f'<div class="skill"><h3>{escape(name)}</h3><p>{escape(text)}</p></div>'
                     for name, text in data.CORE_SKILLS)
    development = ('<ul class="bullets">' + "".join(
        f"<li><b>{escape(name)}</b> – {escape(text)}</li>"
        for name, text in data.PROFESSIONAL_DEVELOPMENT) + "</ul>")
    return ('<div class="main">\n'
            + section("Professional Summary", f"<p>{escape(data.SUMMARY)}</p>")
            + section("Core Skills", skills)
            + section("Professional Experience", "\n".join(map(job, data.EXPERIENCE)))
            + section("Education", "\n".join(map(school, data.EDUCATION)))
            + section("Professional Development", development)
            + section("Case Studies", "\n".join(map(project, data.CASE_STUDIES)))
            + section("References", f"<p>{escape(data.REFERENCES)}</p>")
            + "</div>\n")


def font_css():
    rules = []
    for family, weight, filename in FONTS:
        source = data_uri(HERE / "fonts" / filename, "font/woff2")
        rules.append(f'@font-face{{font-family:"{family}";font-weight:{weight};'
                     f'font-display:swap;src:url({source}) '
                     'format("woff2")}')
    return "\n".join(rules)


def download_bar():
    word_type = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    files = [(PDF, ".pdf", "application/pdf"), (WORD, ".docx", word_type)]
    links = "".join(f'<a hidden data-file download="{escape(FILE_NAME + suffix)}" '
                    f'href="{data_uri(path, mime)}"></a>' for path, suffix, mime in files)
    return (f'<div class="toolbar"><button class="btn" type="button" '
            f'onclick="{DOWNLOAD_SCRIPT}">Download Resume</button>{links}</div>\n')


def render(downloads=True):
    title = f"{FULL_NAME} - {data.ROLE} Resume"
    return f"""<!DOCTYPE html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(data.SUMMARY)}">
<style>
{font_css()}
{CSS}</style>
</head>
<body>
{download_bar() if downloads else ""}<main class="sheet">
{header()}{sidebar()}{main_column()}</main>
</body>
</html>
"""


def find_browser():
    for base in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        for app in (r"Google\Chrome\Application\chrome.exe",
                    r"Microsoft\Edge\Application\msedge.exe"):
            path = Path(os.environ.get(base, "")) / app
            if path.is_file():
                return str(path)
    for name in ("google-chrome", "chromium", "microsoft-edge"):
        if shutil.which(name):
            return shutil.which(name)
    raise SystemExit("Edge or Chrome is needed to create the PDF.")


def write_pdf():
    """Print the page without its download files, so the PDF never contains itself."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        page, pdf = Path(folder, "resume.html"), Path(folder, "resume.pdf")
        page.write_text(render(downloads=False), encoding="utf-8")
        subprocess.run([find_browser(), "--headless=new", "--disable-gpu",
                        f"--user-data-dir={Path(folder, 'profile')}", "--no-first-run",
                        "--no-pdf-header-footer", f"--print-to-pdf={pdf}", page.as_uri()],
                       check=True, timeout=60, stdout=subprocess.DEVNULL,
                       stderr=subprocess.DEVNULL)
        # The browser can hand over to another process and return before the file exists.
        deadline = time.monotonic() + 20
        while not (pdf.exists() and pdf.read_bytes().rstrip().endswith(b"%%EOF")):
            if time.monotonic() > deadline:
                raise SystemExit("The browser did not produce a PDF.")
            time.sleep(0.25)
        PDF.write_bytes(pdf.read_bytes())


def main():
    write_pdf()
    OUTPUT.write_text(render(), encoding="utf-8", newline="\n")
    for path in (PDF, OUTPUT):
        print(f"Built {path} ({path.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
