"""Checks the built page against the resume and its Word version."""
import base64
import re
import unittest
import zipfile
from html.parser import HTMLParser
from xml.etree import ElementTree

from resume.assets import ASSETS_DIR, AssetLibrary
from resume.builder import SiteBuilder
from resume.config import Settings
from resume.content import RESUME
from resume.pdf import PdfPrinter

DOCX = ASSETS_DIR / "resume.docx"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
VOID = {"meta", "link", "br", "img", "input", "hr", "rect", "path", "circle"}


def words(text):
    return re.findall(r"[a-z0-9+#@.]*[a-z0-9+#]", text.lower())


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.open, self.errors, self.text = [], [], []
        self.links, self.downloads = [], []
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "download" in attrs:
            self.downloads.append((attrs["download"], attrs["href"]))
        elif "href" in attrs:
            self.links.append(attrs["href"])
        if tag not in VOID:
            self.open.append(tag)

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        if not self.open or self.open.pop() != tag:
            self.errors.append(tag)

    def handle_data(self, text):
        if not {"style", "title"} & set(self.open):
            self.text.append(text)


class SiteTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.builder = SiteBuilder(RESUME, AssetLibrary(), PdfPrinter(),
                                  Settings.from_environment().output_dir)
        cls.html = cls.builder.page_path.read_text(encoding="utf-8")
        cls.pdf = cls.builder.pdf_path.read_bytes()
        cls.page = Page(cls.html)
        cls.words = words(" ".join(cls.page.text))

    def test_output_is_current(self):
        self.assertEqual(self.html, self.builder.render_page(self.pdf),
                         "run python -m resume build")

    def test_markup_is_balanced(self):
        self.assertEqual((self.page.errors, self.page.open), ([], []))

    def test_no_external_files_needed(self):
        self.assertNotRegex(self.html, r"<script|<link|src=\"(?!data:)|url\((?!data:)")

    def test_nothing_left_from_old_resume(self):
        for old in ("Tshepo", "063 771", "Naaf", "Admin Assistant", "reallygreatsite",
                    "Palm Templeton", "Jabari", "thesic.biz", "utm_source"):
            self.assertNotIn(old.lower(), self.html.lower())

    def test_button_files_match_the_originals(self):
        files = {name: base64.b64decode(url.split("base64,")[1])
                 for name, url in self.page.downloads}
        self.assertEqual(files, {
            "Mr Karabo Nhlamulo Magongwa Resume.pdf": self.pdf,
            "Mr Karabo Nhlamulo Magongwa Resume.docx": DOCX.read_bytes(),
        })
        self.assertTrue(self.pdf.startswith(b"%PDF"))

    def test_every_document_paragraph_is_on_the_page(self):
        with zipfile.ZipFile(DOCX) as archive:
            root = ElementTree.fromstring(archive.read("word/document.xml"))
        haystack = " " + " ".join(self.words) + " "
        available, missing, checked = set(self.words), [], 0
        for paragraph in root.iter(W + "p"):
            text = "".join(n.text or "" if n.tag == W + "t" else " "
                           for n in paragraph.iter() if n.tag in (W + "t", W + "tab"))
            text = text.replace("code.Key", "code. Key")
            wanted = words(text)
            if not wanted:
                continue
            checked += 1
            # Long prose must match in order; short composite lines just need every word.
            ordered = " " + " ".join(wanted) + " " in haystack
            if not (ordered or (len(wanted) <= 11 and set(wanted) <= available)):
                missing.append(text)
        self.assertGreater(checked, 90)
        self.assertEqual(missing, [])

    def test_every_document_link_is_on_the_page(self):
        with zipfile.ZipFile(DOCX) as archive:
            rels = ElementTree.fromstring(archive.read("word/_rels/document.xml.rels"))
        wanted = {r.get("Target") for r in rels if r.get("TargetMode") == "External"}
        self.assertTrue(wanted)
        on_page = {url for url in self.page.links if url.startswith("https://")}
        self.assertEqual(wanted, on_page - {"https://wa.me/27824355859"})


if __name__ == "__main__":
    unittest.main()
