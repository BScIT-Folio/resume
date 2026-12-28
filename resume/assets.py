"""Files that are embedded in the page."""
import base64
from dataclasses import dataclass
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent / "assets"


@dataclass(frozen=True)
class Asset:
    content: bytes
    mime: str

    @classmethod
    def load(cls, name: str, mime: str) -> "Asset":
        return cls((ASSETS_DIR / name).read_bytes(), mime)

    @property
    def data_uri(self) -> str:
        return f"data:{self.mime};base64," + base64.b64encode(self.content).decode("ascii")


@dataclass(frozen=True)
class Font:
    family: str
    weight: str
    asset: Asset

    @property
    def css(self) -> str:
        return (f'@font-face{{font-family:"{self.family}";font-weight:{self.weight};'
                f'font-display:swap;src:url({self.asset.data_uri}) format("woff2")}}')


@dataclass(frozen=True)
class Download:
    """A file the visitor receives from the download button."""

    file_name: str
    asset: Asset


class AssetLibrary:
    """The photo, fonts and Word resume stored with the code."""

    WORD_MIME = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"

    def __init__(self) -> None:
        self.photo = Asset.load("photo.jpg", "image/jpeg")
        self.word_resume = Asset.load("resume.docx", self.WORD_MIME)
        # The Montserrat file is variable, so it covers a range of weights.
        self.fonts = [
            Font("Lato", "400", Asset.load("fonts/lato-400.woff2", "font/woff2")),
            Font("Lato", "700", Asset.load("fonts/lato-700.woff2", "font/woff2")),
            Font("Montserrat", "500 800",
                 Asset.load("fonts/montserrat-variable.woff2", "font/woff2")),
        ]
