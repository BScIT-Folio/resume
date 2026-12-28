"""Turns a resume into one self-contained HTML page."""
from collections.abc import Iterable, Sequence
from html import escape

from resume.assets import AssetLibrary, Download
from resume.models import Certification, Job, Link, Project, Resume, School, Topic
from resume.styles import CSS


class HtmlRenderer:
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

    # The files are embedded in the page, so the button also works offline.
    DOWNLOAD_SCRIPT = ("document.querySelectorAll('[data-file]')"
                       ".forEach((a, i) => setTimeout(() => a.click(), i * 800))")

    def __init__(self, resume: Resume, library: AssetLibrary) -> None:
        self._resume = resume
        self._library = library

    def render(self, downloads: Sequence[Download] = ()) -> str:
        resume = self._resume
        title = f"{resume.person.full_name} - {resume.person.role} Resume"
        fonts = "\n".join(font.css for font in self._library.fonts)
        return f"""<!DOCTYPE html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(resume.summary)}">
<style>
{fonts}
{CSS}</style>
</head>
<body>
{self._download_bar(downloads)}<main class="sheet">
{self._header()}{self._sidebar()}{self._main_column()}</main>
</body>
</html>
"""

    # Page areas

    def _download_bar(self, downloads: Sequence[Download]) -> str:
        if not downloads:
            return ""
        links = "".join(f'<a hidden data-file download="{escape(item.file_name)}" '
                        f'href="{item.asset.data_uri}"></a>' for item in downloads)
        return (f'<div class="toolbar"><button class="btn" type="button" '
                f'onclick="{self.DOWNLOAD_SCRIPT}">Download Resume</button>{links}</div>\n')

    def _header(self) -> str:
        person = self._resume.person
        return (f'<header class="head"><h1><span class="prefix">{escape(person.title)}</span> '
                f'{escape(person.first_names)} '
                f'<span class="last">{escape(person.last_name)}</span></h1>'
                f'<p class="role">{escape(person.role)}</p>'
                f'<p class="qual">{escape(person.qualification)} · Curriculum Vitae</p>'
                "</header>\n")

    def _sidebar(self) -> str:
        resume = self._resume
        photo = (f'<img class="avatar" src="{self._library.photo.data_uri}" width="168" '
                 f'height="168" alt="{escape(resume.person.full_name)}">')
        return (f'<aside class="sidebar">{photo}\n'
                + self._section("Contact", self._contact())
                + self._section("Technologies", self._join(self._technology, resume.technologies))
                + self._section("Corporate / Online Certifications",
                                self._join(self._certification, resume.certifications))
                + "</aside>\n")

    def _main_column(self) -> str:
        resume = self._resume
        development = "".join(f"<li><b>{escape(topic.name)}</b> – {escape(topic.text)}</li>"
                              for topic in resume.professional_development)
        return ('<div class="main">\n'
                + self._section("Professional Summary", f"<p>{escape(resume.summary)}</p>")
                + self._section("Core Skills", self._join(self._skill, resume.core_skills))
                + self._section("Professional Experience",
                                self._join(self._job, resume.experience, "\n"))
                + self._section("Education", self._join(self._school, resume.education, "\n"))
                + self._section("Professional Development",
                                f'<ul class="bullets">{development}</ul>')
                + self._section("Case Studies",
                                self._join(self._project, resume.case_studies, "\n"))
                + self._section("References", f"<p>{escape(resume.references)}</p>")
                + "</div>\n")

    # Resume entries

    def _contact(self) -> str:
        rows = ""
        for point in self._resume.contact:
            value = self._link(Link(point.text, point.url)) if point.url else escape(point.text)
            rows += (f'<li>{self._icon(point.icon)}<span>'
                     f'<span class="sr">{escape(point.label)}: </span>{value}</span></li>')
        quick = self._join(self._link, self._resume.quick_links, " | ")
        return f'<ul class="contact">{rows}<li>{self._icon("link")}<span>{quick}</span></li></ul>'

    def _technology(self, topic: Topic) -> str:
        return (f'<div class="group"><h3>{escape(topic.name)}</h3>'
                f'<p>{escape(topic.text)}</p></div>')

    def _certification(self, item: Certification) -> str:
        return (f'<div class="group"><h3>{escape(item.provider)}</h3>'
                f'{self._bullets(item.courses)}</div>')

    def _skill(self, topic: Topic) -> str:
        return (f'<div class="skill"><h3>{escape(topic.name)}</h3>'
                f'<p>{escape(topic.text)}</p></div>')

    def _job(self, job: Job) -> str:
        intro = ""
        if job.intro:
            intro = f'<p>{escape(job.intro)}</p><p class="label">Key responsibilities:</p>'
        return (f'<article class="entry"><h3>{escape(job.role)}</h3>'
                f'{self._dated_row(self._sub_heading(job.company), job.dates)}{intro}'
                f'{self._bullets(job.duties)}{self._stack(job.stack)}</article>')

    def _school(self, school: School) -> str:
        award = self._sub_heading(school.award) if school.award else ""
        projects = ""
        if school.projects:
            projects = ('<p class="label">University Projects</p>'
                        + self._join(self._project, school.projects))
        return (f'<article class="entry">'
                f'{self._dated_row(f"<h3>{escape(school.name)}</h3>", school.dates)}'
                f"{award}{projects}</article>")

    def _project(self, project: Project) -> str:
        links = self._join(self._link, project.links, " · ")
        return (f'<div class="item"><h4>{escape(project.name)}</h4><p>{escape(project.text)}</p>'
                f'{self._stack(project.stack)}<p class="links">{links}</p></div>')

    # Small pieces of markup

    @staticmethod
    def _join(render, items: Iterable, separator: str = "") -> str:
        return separator.join(render(item) for item in items)

    @staticmethod
    def _section(title: str, body: str) -> str:
        return f"<section>\n<h2>{escape(title)}</h2>\n{body}\n</section>\n"

    @staticmethod
    def _link(link: Link) -> str:
        external = ' target="_blank" rel="noopener"' if link.url.startswith("http") else ""
        return f'<a href="{escape(link.url)}"{external}>{escape(link.label)}</a>'

    @classmethod
    def _icon(cls, name: str) -> str:
        return f'<svg viewBox="0 0 24 24" aria-hidden="true">{cls.ICONS[name]}</svg>'

    @staticmethod
    def _bullets(items: Iterable[str]) -> str:
        return '<ul class="bullets">' + "".join(f"<li>{escape(i)}</li>" for i in items) + "</ul>"

    @staticmethod
    def _stack(stack: Topic) -> str:
        return f'<p class="stack"><b>{escape(stack.name)}</b> - {escape(stack.text)}</p>'

    @staticmethod
    def _dated_row(content: str, dates: str) -> str:
        return f'<div class="row">{content}<span class="date">{escape(dates)}</span></div>'

    @staticmethod
    def _sub_heading(text: str) -> str:
        return f'<p class="sub">{escape(text)}</p>'
