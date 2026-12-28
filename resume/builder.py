"""Build stage: turns the resume into a folder that any web server can host."""
import logging
from pathlib import Path

from resume.assets import Asset, AssetLibrary, Download
from resume.models import Resume
from resume.pdf import PdfPrinter
from resume.rendering import HtmlRenderer

log = logging.getLogger(__name__)


class SiteBuilder:
    def __init__(self, resume: Resume, library: AssetLibrary, printer: PdfPrinter,
                 output_dir: Path) -> None:
        self._resume = resume
        self._library = library
        self._printer = printer
        self._renderer = HtmlRenderer(resume, library)
        self.page_path = output_dir / "index.html"
        self.pdf_path = output_dir / f"{resume.file_name}.pdf"

    def build(self) -> None:
        self.page_path.parent.mkdir(parents=True, exist_ok=True)
        # The printed page has no downloads, so the PDF never contains itself.
        pdf = self._printer.print(self._renderer.render())
        self.pdf_path.write_bytes(pdf)
        self.page_path.write_text(self.render_page(pdf), encoding="utf-8", newline="\n")
        for path in (self.pdf_path, self.page_path):
            log.info("Built %s (%d KB)", path, path.stat().st_size // 1024)

    def render_page(self, pdf: bytes) -> str:
        name = self._resume.file_name
        return self._renderer.render([
            Download(f"{name}.pdf", Asset(pdf, "application/pdf")),
            Download(f"{name}.docx", self._library.word_resume),
        ])
