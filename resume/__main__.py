"""Command line: python -m resume build | serve"""
import argparse
import logging
import sys

from resume.assets import AssetLibrary
from resume.builder import SiteBuilder
from resume.config import ConfigError, Settings
from resume.content import RESUME
from resume.pdf import PdfError, PdfPrinter
from resume.server import SiteServer

log = logging.getLogger("resume")


class Application:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    def build(self) -> None:
        printer = PdfPrinter(self._settings.browser)
        SiteBuilder(RESUME, AssetLibrary(), printer, self._settings.output_dir).build()

    def serve(self) -> None:
        settings = self._settings
        SiteServer(settings.output_dir, settings.host, settings.port).run()


def main() -> int:
    parser = argparse.ArgumentParser(prog="python -m resume", description=__doc__)
    parser.add_argument("command", choices=("build", "serve"))
    command = parser.parse_args().command
    try:
        settings = Settings.from_environment()
        # Logs are a stream on stdout; the environment decides where they go.
        logging.basicConfig(stream=sys.stdout, level=settings.log_level,
                            format="%(asctime)s %(levelname)s %(name)s: %(message)s")
        getattr(Application(settings), command)()
    except (ConfigError, PdfError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
