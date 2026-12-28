import tempfile
import threading
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen

from resume.server import SiteServer


class SiteServerTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def test_refuses_to_start_before_the_build(self):
        with self.assertRaises(FileNotFoundError):
            SiteServer(self.folder, "127.0.0.1", 0)

    def test_serves_the_site_but_not_the_source(self):
        (self.folder / "index.html").write_text("resume", encoding="utf-8")
        (self.folder / ".git").mkdir()
        (self.folder / ".git" / "config").write_text("private", encoding="utf-8")
        (self.folder / "README.md").write_text("source", encoding="utf-8")
        server = SiteServer(self.folder, "127.0.0.1", 0)
        thread = threading.Thread(target=server.serve)
        thread.start()
        self.addCleanup(thread.join)
        self.addCleanup(server.stop)
        with self.assertNoLogs("resume", "ERROR"):
            for path in ("/", "/index.html"):
                with urlopen(server.url + path, timeout=5) as response:
                    self.assertEqual(response.read(), b"resume")
            for path in ("/.git/config", "/.git/", "/README.md", "/missing.html"):
                with self.subTest(path), self.assertRaises(HTTPError) as caught:
                    urlopen(server.url + path, timeout=5)
                caught.exception.close()
                self.assertEqual(caught.exception.code, 404)
