"""Run stage: serves the built folder. Keeps no state between requests."""
import logging
import signal
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

log = logging.getLogger(__name__)


class SiteRequestHandler(SimpleHTTPRequestHandler):
    PUBLISHED = {".html", ".pdf"}

    def send_head(self):
        """Serve only the built files, because the folder can also hold the source code."""
        root, path = Path(self.directory), Path(self.translate_path(self.path))
        if path != root and (path.parent != root or path.suffix not in self.PUBLISHED):
            self.send_error(404)
            return None
        return super().send_head()

    def log_message(self, format: str, *args) -> None:
        log.info("%s %s", self.address_string(), format % args)


class SiteServer:
    def __init__(self, folder: Path, host: str, port: int) -> None:
        if not (folder / "index.html").is_file():
            raise FileNotFoundError(f"Nothing to serve in {folder}. Run the build first.")
        handler = partial(SiteRequestHandler, directory=str(folder.resolve()))
        self._server = ThreadingHTTPServer((host, port), handler)

    @property
    def url(self) -> str:
        host, port = self._server.server_address[:2]
        return f"http://{host}:{port}"

    def run(self) -> None:
        """Serve until interrupted or told to terminate."""
        signal.signal(signal.SIGTERM, lambda *_: threading.Thread(target=self.stop).start())
        log.info("Serving the resume at %s (Ctrl+C to stop)", self.url)
        try:
            self.serve()
        except KeyboardInterrupt:
            pass
        log.info("Stopped")

    def serve(self) -> None:
        with self._server:
            self._server.serve_forever()

    def stop(self) -> None:
        self._server.shutdown()
