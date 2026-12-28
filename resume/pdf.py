"""Prints a page to PDF with an installed browser."""
import logging
import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

log = logging.getLogger(__name__)


class PdfError(Exception):
    """The PDF could not be created."""


class PdfPrinter:
    WINDOWS_FOLDERS = ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA")
    WINDOWS_APPS = (r"Google\Chrome\Application\chrome.exe",
                    r"Microsoft\Edge\Application\msedge.exe")
    COMMANDS = ("google-chrome", "chromium", "microsoft-edge")

    def __init__(self, browser: str | None = None, timeout: float = 60) -> None:
        self._browser = browser
        self._timeout = timeout

    def print(self, html: str) -> bytes:
        browser = self._find_browser()
        log.info("Printing the PDF with %s", browser)
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
            page, pdf = Path(folder, "resume.html"), Path(folder, "resume.pdf")
            page.write_text(html, encoding="utf-8")
            command = [browser, "--headless=new", "--disable-gpu", "--no-first-run",
                       f"--user-data-dir={Path(folder, 'profile')}", "--no-pdf-header-footer",
                       f"--print-to-pdf={pdf}", page.as_uri()]
            try:
                subprocess.run(command, check=True, timeout=self._timeout, capture_output=True)
            except (OSError, subprocess.SubprocessError) as error:
                detail = (getattr(error, "stderr", None) or b"").decode("utf-8", "replace")
                raise PdfError(f"The browser failed: {error} {detail[-500:]}".strip()) from error
            return self._wait_for(pdf)

    def _find_browser(self) -> str:
        if self._browser:
            found = shutil.which(self._browser)
            if not found:
                raise PdfError(f"RESUME_BROWSER was not found: {self._browser}")
            return found
        for folder in self.WINDOWS_FOLDERS:
            for app in self.WINDOWS_APPS:
                path = Path(os.environ.get(folder, ""), app)
                if path.is_file():
                    return str(path)
        for command in self.COMMANDS:
            if found := shutil.which(command):
                return found
        raise PdfError("Install Chrome or Edge, or set RESUME_BROWSER to a Chromium browser.")

    def _wait_for(self, pdf: Path) -> bytes:
        # The browser can hand over to another process and return before the file is complete.
        deadline = time.monotonic() + self._timeout
        while time.monotonic() < deadline:
            if pdf.exists():
                content = pdf.read_bytes()
                if content.rstrip().endswith(b"%%EOF"):
                    return content
            time.sleep(0.25)
        raise PdfError("The browser did not produce a PDF.")
